from datetime import datetime

from sqlalchemy import BigInteger, Boolean, DateTime, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


# Represents an organization using the Nexora Cloud platform.
class Tenant(Base):

    __tablename__ = "tenants"

    # Unique identifier for each organization.
    id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True,
        autoincrement=True
    )

    # Organization's display name.
    name: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    # Unique, URL-friendly organization identifier.
    slug: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        nullable=False
    )

    # Determines whether this organization can use the platform.
    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        server_default="true",
        nullable=False
    )

    # Automatically records when the organization is created.
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    # Automatically updates when the organization record changes.
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )

    # Records when the tenant is soft-deleted.
    # None means the tenant has not been deleted.
    deleted_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
        default=None
    )

    # Connects the tenant to its user memberships.
    memberships: Mapped[list["TenantMembership"]] = relationship(
        back_populates="tenant",
        passive_deletes="all"
    )

    # Provides a readable representation while debugging.
    def __repr__(self):
        return f"Tenant(id={self.id}, name='{self.name}', slug='{self.slug}')"