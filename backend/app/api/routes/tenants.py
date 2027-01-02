
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.tenant import (
    TenantCreate,
    TenantResponse,
    TenantUpdate,
    TenantStatusUpdate
)
from app.services.tenant_service import (
    TenantConflictError,
    TenantValidationError,
    create_tenant,
    get_tenant,
    get_all_tenants,
    update_tenant,
    update_tenant_status,
    soft_delete_tenant,
    restore_tenant
)


router = APIRouter()


# Register a new organization on Nexora Cloud.
@router.post(
    "/",
    response_model=TenantResponse,
    status_code=status.HTTP_201_CREATED,
    tags=["Tenants"]
)
def register_tenant(
    tenant_data: TenantCreate,
    db: Session = Depends(get_db)
):

    try:
        # Delegate tenant creation to the service layer.
        tenant = create_tenant(db, tenant_data)

        return tenant

    except TenantConflictError as error:
        # Return HTTP 409 when the tenant slug already exists.
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(error)
        )



# Retrieve a tenant using its unique ID.
@router.get(
    "/{tenant_id}",
    response_model=TenantResponse,
    tags=["Tenants"]
)
def retrieve_tenant(
    tenant_id: int,
    db: Session = Depends(get_db)
):

    # Retrieve the tenant from the service layer.
    tenant = get_tenant(db, tenant_id)

    # Return HTTP 404 when the tenant does not exist.
    if tenant is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tenant not found"
        )

    return tenant


# Retrieve tenants with validated pagination parameters.
@router.get("/", response_model=list[TenantResponse])
def list_tenants(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=20, ge=1, le=100),
    db: Session = Depends(get_db)
):

    # Retrieve the requested page of tenants.
    return get_all_tenants(
        db,
        skip=skip,
        limit=limit
    )


# Partially update an existing tenant.
@router.patch(
    "/{tenant_id}",
    response_model=TenantResponse,
    tags=["Tenants"]
)
def modify_tenant(
    tenant_id: int,
    tenant_data: TenantUpdate,
    db: Session = Depends(get_db)
):

    try:
        # Delegate the update operation to the service layer.
        tenant = update_tenant(db, tenant_id, tenant_data)

        # Return HTTP 404 when the tenant does not exist.
        if tenant is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Tenant not found"
            )

        return tenant

    except TenantConflictError as error:
        # Return HTTP 409 for duplicate tenant slugs.
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(error)
        )

    except TenantValidationError as error:
        # Return HTTP 422 for invalid update requests.
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=str(error)
        )

# Activate or deactivate a tenant.
@router.patch("/{tenant_id}/status", response_model=TenantResponse)
def change_tenant_status(
    tenant_id: int,
    status_data: TenantStatusUpdate,
    db: Session = Depends(get_db)
):

    # Update the tenant's activation status through the service layer.
    tenant = update_tenant_status(
        db,
        tenant_id,
        status_data.is_active
    )

    # Return 404 if the tenant does not exist.
    if tenant is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tenant not found"
        )

    return tenant

# Soft-delete a tenant while preserving its database record.
@router.delete("/{tenant_id}", response_model=TenantResponse)
def delete_tenant(
    tenant_id: int,
    db: Session = Depends(get_db)
):

    tenant = soft_delete_tenant(db, tenant_id)

    if tenant is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tenant not found or already deleted"
        )

    return tenant


# Restore a previously soft-deleted tenant.
@router.post("/{tenant_id}/restore", response_model=TenantResponse)
def restore_deleted_tenant(
    tenant_id: int,
    db: Session = Depends(get_db)
):

    tenant = restore_tenant(db, tenant_id)

    if tenant is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tenant not found or not deleted"
        )

    return tenant