from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.database import get_db
from app.models.review import Review
from app.models.product import Product
from app.models.user import User
from app.schemas.review import ReviewCreate
from app.services.auth_service import get_current_user

router = APIRouter(
    prefix="/reviews",
    tags=["Reviews"]
)

@router.post("/{product_id}")
def add_review(
    product_id: int,
    review: ReviewCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    existing = db.query(Review).filter(
        Review.user_id == current_user.id,
        Review.product_id == product_id
    ).first()

    if existing:
        raise HTTPException(
            status_code=400,
            detail="You already reviewed this product"
        )

    new_review = Review(
        user_id=current_user.id,
        product_id=product_id,
        rating=review.rating,
        comment=review.comment
    )

    db.add(new_review)
    db.commit()
    db.refresh(new_review)

    return new_review

@router.get("/{product_id}")
def get_reviews(
    product_id: int,
    db: Session = Depends(get_db)
):

    reviews = db.query(Review).filter(
        Review.product_id == product_id
    ).all()

    return reviews

@router.get("/{product_id}/rating")
def average_rating(
    product_id: int,
    db: Session = Depends(get_db)
):

    avg = db.query(
        func.avg(Review.rating)
    ).filter(
        Review.product_id == product_id
    ).scalar()

    total = db.query(Review).filter(
        Review.product_id == product_id
    ).count()

    return {
        "average_rating": round(avg, 2) if avg else 0,
        "total_reviews": total
    }

@router.delete("/{review_id}")
def delete_review(
    review_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    review = db.query(Review).filter(
        Review.id == review_id
    ).first()

    if not review:
        raise HTTPException(
            status_code=404,
            detail="Review not found"
        )

    if (
        review.user_id != current_user.id
        and current_user.role != "admin"
    ):
        raise HTTPException(
            status_code=403,
            detail="Not allowed"
        )

    db.delete(review)
    db.commit()

    return {
        "message": "Review deleted"
    }
