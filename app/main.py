from fastapi import FastAPI

from app.database import Base, engine

from app.models.user import User
from app.models.product import Product
from app.models.cart import Cart
from app.models.cart_item import CartItem
from app.models.order import Order
from app.models.order_item import OrderItem
from app.models.review import Review
from app.models.wishlist import Wishlist
from app.models.coupon import Coupon
from app.models.address import Address

from app.routes.auth import router as auth_router
from app.routes.products import router as product_router
from app.routes.cart import router as cart_router
from app.routes.orders import router as order_router
from app.routes.reviews import router as review_router
from app.routes.wishlist import router as wishlist_router
from app.routes.coupons import router as coupon_router
from app.routes.address import router as address_router
from app.routes.payment import router as payment_router
from app.routes.admin import router as admin_router

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(auth_router)
app.include_router(product_router)
app.include_router(cart_router)
app.include_router(order_router)
app.include_router(review_router)
app.include_router(wishlist_router)
app.include_router(coupon_router)
app.include_router(address_router)
app.include_router(payment_router)
app.include_router(admin_router)





@app.get("/")
def home():
    return {
        "message": "E-Commerce API"
    }