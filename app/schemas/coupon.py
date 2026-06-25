from pydantic import BaseModel


class CouponCreate(BaseModel):
    code: str
    discount: float
    discount_type: str


class CouponResponse(BaseModel):
    id: int
    code: str
    discount: float
    discount_type: str
    active: bool

    class Config:
        from_attributes = True