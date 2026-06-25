from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.coupon import Coupon
from app.models.user import User
from app.schemas.coupon import CouponCreate, CouponResponse
from app.services.auth_service import require_admin

router = APIRouter(
    prefix="/coupons",
    tags=["Coupons"]
)

@router.post("/", response_model=CouponResponse)
def create_coupon(
    coupon: CouponCreate,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin)
):

    existing = db.query(Coupon).filter(
        Coupon.code == coupon.code
    ).first()

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Coupon already exists"
        )

    new_coupon = Coupon(
        code=coupon.code.upper(),
        discount=coupon.discount,
        discount_type=coupon.discount_type
    )

    db.add(new_coupon)
    db.commit()
    db.refresh(new_coupon)

    return new_coupon

@router.get("/", response_model=list[CouponResponse])
def get_coupons(db: Session = Depends(get_db)):
    return db.query(Coupon).all()

