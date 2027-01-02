from pydantic import BaseModel


# Defines the request body for activating or deactivating a tenant.
class TenantStatusUpdate(BaseModel):

    is_active: bool

