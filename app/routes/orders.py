from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.cart import Cart
from app.models.order import Order
from app.models.user import User
from app.schemas.order import OrderResponse
from app.services.auth_service import get_current_user
from app.models.coupon import Coupon

router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)


@router.post("/checkout", response_model=OrderResponse)
def checkout(
    coupon_code: str | None = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    cart = db.query(Cart).filter(
        Cart.user_id == current_user.id
    ).first()

    if not cart or len(cart.items) == 0:
        raise HTTPException(
            status_code=400,
            detail="Cart is empty"
        )

    total = 0

    for item in cart.items:
        total += item.quantity * item.product.price

    if coupon_code:

        coupon = db.query(Coupon).filter(
            Coupon.code == coupon_code.upper(),
            Coupon.active == True
        ).first()

        if not coupon:
            raise HTTPException(
                status_code=404,
                detail="Invalid coupon"
            )

        if coupon.discount_type == "percentage":
            total -= total * coupon.discount / 100

        else:
            total -= coupon.discount

        total = max(total, 0)

    order = Order(
        user_id=current_user.id,
        total=total,
        status="Pending"
    )

    db.add(order)
    db.commit()
    db.refresh(order)
    # Create Order Items
    for item in cart.items:
        order_item = OrderItem(
            order_id=order.id,
            product_id=item.product_id,
            quantity=item.quantity,
            price=item.product.price
        )

        db.add(order_item)

        # Reduce stock
        if item.quantity > item.product.stock:
            raise HTTPException(
                status_code=400,
                detail=f"Not enough stock for {item.product.name}"
            )

        item.product.stock -= item.quantity
    for item in cart.items:
        db.delete(item)

    db.commit()

    return order


@router.get("/", response_model=list[OrderResponse])
def get_orders(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return db.query(Order).filter(
        Order.user_id == current_user.id
    ).all()