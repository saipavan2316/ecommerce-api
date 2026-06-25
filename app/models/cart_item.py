from sqlalchemy import Column, ForeignKey, Integer
from sqlalchemy.orm import relationship

from app.database import Base


class CartItem(Base):
    __tablename__ = "cart_items"

    id = Column(Integer, primary_key=True)

    cart_id = Column(Integer, ForeignKey("carts.id"))

    product_id = Column(Integer, ForeignKey("products.id"))

    quantity = Column(Integer, default=1)

    cart = relationship("Cart", back_populates="items")

    product = relationship("Product")