from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, model_validator


# Defines the data required when creating a tenant.
class TenantCreate(BaseModel):

    name: str = Field(
        min_length=2,
        max_length=150
    )

    slug: str = Field(
        min_length=2,
        max_length=100,
        pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$"
    )


# Defines the tenant data returned by the API.
class TenantResponse(BaseModel):

    id: int
    name: str
    slug: str
    is_active: bool
    created_at: datetime
    updated_at: datetime
    deleted_at: datetime | None = None

    model_config = ConfigDict(from_attributes=True)


# Defines the fields that can be changed when updating a tenant.
class TenantUpdate(BaseModel):

    name: str | None = Field(
        default=None,
        min_length=2,
        max_length=150
    )

    slug: str | None = Field(
        default=None,
        min_length=2,
        max_length=100,
        pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$"
    )

    # Reject explicitly supplied null values while allowing omitted fields.
    @model_validator(mode="before")
    @classmethod
    def reject_null_values(cls, values):

        if isinstance(values, dict):
            if any(value is None for value in values.values()):
                raise ValueError("Tenant fields cannot be null")

        return values


# Defines the request body for activating or deactivating a tenant.
class TenantStatusUpdate(BaseModel):

    is_active: bool