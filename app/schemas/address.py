from pydantic import BaseModel


class AddressCreate(BaseModel):
    full_name: str
    phone: str
    street: str
    city: str
    state: str
    country: str
    postal_code: str
    is_default: bool = False


class AddressResponse(BaseModel):
    id: int
    full_name: str
    phone: str
    street: str
    city: str
    state: str
    country: str
    postal_code: str
    is_default: bool

    class Config:
        from_attributes = True