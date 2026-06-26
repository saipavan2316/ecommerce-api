from fastapi import APIRouter, Depends

from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models.order_item import OrderItem
from app.database import get_db
from app.services.auth_service import require_admin
from app.models.user import User
from app.models.order import Order
from app.models.product import Product

router = APIRouter(
    prefix="/admin",
    tags=["Admin"]
)

@router.get("/users")
def get_users(
    db: Session = Depends(get_db),
    current_admin=Depends(require_admin)
):
    ...


@router.get("/users")
def get_users(
    db: Session = Depends(get_db),
    current_admin=Depends(require_admin)
):
    return db.query(User).all()


@router.get("/orders")
def get_orders(
    db: Session = Depends(get_db),
    current_admin=Depends(require_admin)
):
    return db.query(Order).all()


@router.get("/products")
def get_products(
    db: Session = Depends(get_db),
    current_admin=Depends(require_admin)
):
    return db.query(Product).all()

from sqlalchemy import func


@router.get("/sales")
def sales_dashboard(
    db: Session = Depends(get_db),
    current_admin=Depends(require_admin)
):

    total_users = db.query(func.count(User.id)).scalar()

    total_products = db.query(func.count(Product.id)).scalar()

    total_orders = db.query(func.count(Order.id)).scalar()

    total_revenue = (
        db.query(func.sum(Order.total))
        .filter(Order.status == "Paid")
        .scalar()
        or 0
    )

    products_sold = (
        db.query(func.sum(OrderItem.quantity))
        .scalar()
        or 0
    )

    top_products = (
        db.query(
            Product.name,
            func.sum(OrderItem.quantity).label("sold")
        )
        .join(OrderItem)
        .group_by(Product.id)
        .order_by(func.sum(OrderItem.quantity).desc())
        .limit(5)
        .all()
    )

    return {
        "total_users": total_users,
        "total_products": total_products,
        "total_orders": total_orders,
        "total_revenue": total_revenue,
        "products_sold": products_sold,
        "top_products": [
            {
                "name": name,
                "sold": sold
            }
            for name, sold in top_products
        ]
    }

@router.get("/order-items")
def get_order_items(
    db: Session = Depends(get_db),
    current_admin=Depends(require_admin)
):
    return db.query(OrderItem).all()



