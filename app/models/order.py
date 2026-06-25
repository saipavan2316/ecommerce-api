from sqlalchemy import Column, Float, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from app.database import Base


class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, ForeignKey("users.id"))

    total = Column(Float)

    status = Column(String, default="Pending")

    # Stripe fields
    payment_intent = Column(String, nullable=True)

    stripe_session_id = Column(String, nullable=True)

    user = relationship("User")

    items = relationship(
        "OrderItem",
        back_populates="order",
        cascade="all, delete"
    )