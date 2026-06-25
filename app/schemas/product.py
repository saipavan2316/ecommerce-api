from pydantic import BaseModel


class ProductCreate(BaseModel):
    name: str
    description: str
    price: float
    stock: int
    category: str
    image_url: str | None = None


class ProductUpdate(BaseModel):
    name: str
    description: str
    price: float
    stock: int
    category: str
    image_url: str | None = None


class ProductResponse(BaseModel):
    id: int
    name: str
    description: str
    price: float
    stock: int
    category: str
    image_url: str | None

    class Config:
        from_attributes = True