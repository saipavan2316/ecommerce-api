from sqlalchemy import Boolean, Column, Float, Integer, String

from app.database import Base


class Coupon(Base):
    __tablename__ = "coupons"

    id = Column(Integer, primary_key=True, index=True)

    code = Column(String, unique=True, nullable=False)

    discount = Column(Float, nullable=False)

    discount_type = Column(String, nullable=False)
    # percentage or fixed

    active = Column(Boolean, default=True)