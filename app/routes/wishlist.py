from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.product import Product
from app.models.user import User
from app.models.wishlist import Wishlist
from app.services.auth_service import get_current_user

router = APIRouter(
    prefix="/wishlist",
    tags=["Wishlist"]
)

@router.post("/{product_id}")
def add_to_wishlist(
    product_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):

    product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    existing = db.query(Wishlist).filter(
        Wishlist.user_id == current_user.id,
        Wishlist.product_id == product_id
    ).first()

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Already in wishlist"
        )

    item = Wishlist(
        user_id=current_user.id,
        product_id=product_id
    )

    db.add(item)
    db.commit()

    return {
        "message": "Added to wishlist"
    }

@router.get("/")
def get_wishlist(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):

    items = db.query(Wishlist).filter(
        Wishlist.user_id == current_user.id
    ).all()

    return [
        {
            "product_id": item.product.id,
            "name": item.product.name,
            "price": item.product.price
        }
        for item in items
    ]

@router.delete("/{product_id}")
def remove_from_wishlist(
    product_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):

    item = db.query(Wishlist).filter(
        Wishlist.user_id == current_user.id,
        Wishlist.product_id == product_id
    ).first()

    if not item:
        raise HTTPException(
            status_code=404,
            detail="Not found"
        )

    db.delete(item)
    db.commit()

    return {
        "message": "Removed from wishlist"
    }

