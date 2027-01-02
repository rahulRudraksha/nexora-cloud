from datetime import datetime

from sqlalchemy import BigInteger, Boolean, DateTime, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


# Represents a predefined access role.
class Role(Base):

    __tablename__ = "roles"

    # Unique identifier for each role.
    id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True,
        autoincrement=True
    )

    # Unique role name used by authorization logic.
    name: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        nullable=False
    )

    # Explains the responsibilities associated with this role.
    description: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True
    )

    # Records when the role is created.
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    # Connects the role to tenant memberships.
    memberships: Mapped[list["TenantMembership"]] = relationship(
        back_populates="role",
        passive_deletes="all"
    )

    def __repr__(self):
        return f"Role(id={self.id}, name='{self.name}')"