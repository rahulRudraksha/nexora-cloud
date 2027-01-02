from datetime import datetime

from sqlalchemy import BigInteger, Boolean, DateTime, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


# Represents a global user identity on Nexora Cloud.
class User(Base):

    __tablename__ = "users"

    # Unique identifier for each user.
    id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True,
        autoincrement=True
    )

    # Email is globally unique across all tenants.
    email: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        nullable=False
    )

    # Stores a secure password hash, never a plaintext password.
    password_hash: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    # User's display name.
    full_name: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    # Controls whether the user can authenticate.
    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        server_default="true",
        nullable=False
    )

    # Indicates whether the user has verified their email.
    email_verified: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        server_default="false",
        nullable=False
    )

    # Records when the user account is created.
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    # Records the latest ORM-managed account update.
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )

    # Connects the user to their tenant memberships.
    memberships: Mapped[list["TenantMembership"]] = relationship(
        back_populates="user",
        passive_deletes="all"
    )

    def __repr__(self):
        return f"User(id={self.id}, email='{self.email}')"