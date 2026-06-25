from sqlalchemy import Boolean, Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from app.database import Base


class Address(Base):
    __tablename__ = "addresses"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, ForeignKey("users.id"))

    full_name = Column(String, nullable=False)

    phone = Column(String, nullable=False)

    street = Column(String, nullable=False)

    city = Column(String, nullable=False)

    state = Column(String, nullable=False)

    country = Column(String, nullable=False)

    postal_code = Column(String, nullable=False)

    is_default = Column(Boolean, default=False)

    user = relationship("User")