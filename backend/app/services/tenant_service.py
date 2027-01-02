
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from datetime import datetime, timezone

from app.models.tenant import Tenant
from app.schemas.tenant import TenantCreate, TenantUpdate

# Represents a conflict with existing tenant data.
class TenantConflictError(Exception):
    pass


# Represents invalid tenant update input.
class TenantValidationError(Exception):
    pass


# Creates a new tenant while protecting against duplicate slugs.
def create_tenant(db: Session, tenant_data: TenantCreate) -> Tenant:

    # Perform an early check to provide a friendly duplicate error.
    existing_tenant = db.scalar(
        select(Tenant).where(Tenant.slug == tenant_data.slug)
    )

    if existing_tenant:
        raise TenantConflictError(
            "A tenant with this slug already exists"
        )

    # Convert validated Pydantic data into a SQLAlchemy model.
    tenant = Tenant(
        name=tenant_data.name,
        slug=tenant_data.slug
    )

    db.add(tenant)

    try:
        # Attempt to persist the tenant in PostgreSQL.
        _commit_or_rollback(db)

    except IntegrityError as error:
        # Roll back the failed transaction before doing anything else.
        db.rollback()

        # Identify whether PostgreSQL rejected the unique slug constraint.
        original_error = error.orig
        diagnostic = getattr(original_error, "diag", None)
        constraint_name = getattr(diagnostic, "constraint_name", None)

        if constraint_name == "tenants_slug_key":
            raise TenantConflictError(
                "A tenant with this slug already exists"
            ) from error

        # Do not hide unrelated database integrity errors.
        raise

    # Retrieve database-generated values such as ID and timestamps.
    db.refresh(tenant)

    return tenant


# Retrieve a tenant only if it has not been deleted.
def get_tenant(db: Session, tenant_id: int) -> Tenant | None:

    query = select(Tenant).where(
        Tenant.id == tenant_id,
        Tenant.deleted_at.is_(None)
    )

    return db.scalar(query)


# Retrieve only non-deleted tenants using pagination.
def get_all_tenants(
    db: Session,
    skip: int = 0,
    limit: int = 20
) -> list[Tenant]:

    query = (
        select(Tenant)
        .where(Tenant.deleted_at.is_(None))
        .order_by(Tenant.id)
        .offset(skip)
        .limit(limit)
    )

    return list(db.scalars(query).all())


# Update an existing tenant using only the fields supplied.
def update_tenant(
    db: Session,
    tenant_id: int,
    tenant_data: TenantUpdate
) -> Tenant | None:

    # Do not allow updates to deleted tenants.
    tenant = db.scalar(
        select(Tenant).where(
            Tenant.id == tenant_id,
            Tenant.deleted_at.is_(None)
        )
    )

    if tenant is None:
        return None

    # Extract only fields explicitly supplied in the request.
    update_data = tenant_data.model_dump(exclude_unset=True)

    # Reject requests that do not contain any fields to update.
    if not update_data:
        raise TenantValidationError(
            "At least one field must be provided for update"
        )

    # Reject explicitly supplied null values.
    if any(value is None for value in update_data.values()):
        raise TenantValidationError(
            "Tenant fields cannot be null"
        )

    # Check whether the requested slug belongs to another tenant.
    if "slug" in update_data:
        existing_tenant = db.scalar(
            select(Tenant).where(
                Tenant.slug == update_data["slug"],
                Tenant.id != tenant_id
            )
        )

        if existing_tenant:
            raise TenantConflictError(
                "A tenant with this slug already exists"
            )

    # Apply the supplied changes to the SQLAlchemy model.
    for field, value in update_data.items():
        setattr(tenant, field, value)

    try:
        # Persist the changes to PostgreSQL.
        _commit_or_rollback(db)

    except IntegrityError as error:
        # Roll back the failed transaction.
        db.rollback()

        # Inspect the database constraint that caused the failure.
        original_error = error.orig
        diagnostic = getattr(original_error, "diag", None)
        constraint_name = getattr(diagnostic, "constraint_name", None)

        # Handle a concurrent duplicate slug update.
        if constraint_name == "tenants_slug_key":
            raise TenantConflictError(
                "A tenant with this slug already exists"
            ) from error

        # Re-raise unexpected database errors.
        raise

    # Refresh the object with the latest database values.
    db.refresh(tenant)

    return tenant



# Activate or deactivate an existing tenant.
def update_tenant_status(
    db: Session,
    tenant_id: int,
    is_active: bool
) -> Tenant | None:

    # Retrieve only tenants that have not been soft-deleted.
    tenant = db.scalar(
        select(Tenant).where(
            Tenant.id == tenant_id,
            Tenant.deleted_at.is_(None)
        )
    )

    # Return None if the tenant does not exist.
    if tenant is None:
        return None

    # Update the tenant's activation status.
    tenant.is_active = is_active

    # Persist the status change.
    _commit_or_rollback(db)

    # Refresh the object with the latest database values.
    db.refresh(tenant)

    return tenant

# Soft-delete a tenant without physically removing its database record.
def soft_delete_tenant(
    db: Session,
    tenant_id: int
) -> Tenant | None:

    # Retrieve the tenant.
    tenant = db.get(Tenant, tenant_id)

    # Return None if the tenant does not exist or is already deleted.
    if tenant is None or tenant.deleted_at is not None:
        return None

    # Record the deletion timestamp and deactivate the tenant.
    tenant.deleted_at = datetime.now(timezone.utc)
    tenant.is_active = False

    # Persist the changes.
    _commit_or_rollback(db)

    # Refresh the tenant with the latest database values.
    db.refresh(tenant)

    return tenant

# Restore a previously soft-deleted tenant.
def restore_tenant(
    db: Session,
    tenant_id: int
) -> Tenant | None:

    # Retrieve the tenant.
    tenant = db.get(Tenant, tenant_id)

    # Return None if the tenant does not exist or is not deleted.
    if tenant is None or tenant.deleted_at is None:
        return None

    # Clear the deletion timestamp.
    tenant.deleted_at = None

    # Keep the tenant inactive until explicitly activated.
    tenant.is_active = False

    # Persist the restoration.
    _commit_or_rollback(db)

    # Refresh the tenant with the latest database values.
    db.refresh(tenant)

    return tenant

# Commit a database transaction and roll back if anything fails.
def _commit_or_rollback(db: Session) -> None:

    try:
        db.commit()

    except Exception:
        db.rollback()
        raise