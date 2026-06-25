from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.address import Address
from app.models.user import User
from app.schemas.address import AddressCreate, AddressResponse
from app.services.auth_service import get_current_user

router = APIRouter(
    prefix="/addresses",
    tags=["Addresses"]
)

@router.post("/", response_model=AddressResponse)
def create_address(
    address: AddressCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    if address.is_default:
        db.query(Address).filter(
            Address.user_id == current_user.id
        ).update({"is_default": False})

    new_address = Address(
        user_id=current_user.id,
        full_name=address.full_name,
        phone=address.phone,
        street=address.street,
        city=address.city,
        state=address.state,
        country=address.country,
        postal_code=address.postal_code,
        is_default=address.is_default,
    )

    db.add(new_address)
    db.commit()
    db.refresh(new_address)

    return new_address

@router.get("/", response_model=list[AddressResponse])
def get_addresses(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    return db.query(Address).filter(
        Address.user_id == current_user.id
    ).all()

@router.put("/{address_id}", response_model=AddressResponse)
def update_address(
    address_id: int,
    updated: AddressCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    address = db.query(Address).filter(
        Address.id == address_id,
        Address.user_id == current_user.id
    ).first()

    if not address:
        raise HTTPException(status_code=404, detail="Address not found")

    if updated.is_default:
        db.query(Address).filter(
            Address.user_id == current_user.id
        ).update({"is_default": False})

    address.full_name = updated.full_name
    address.phone = updated.phone
    address.street = updated.street
    address.city = updated.city
    address.state = updated.state
    address.country = updated.country
    address.postal_code = updated.postal_code
    address.is_default = updated.is_default

    db.commit()
    db.refresh(address)

    return address

@router.delete("/{address_id}")
def delete_address(
    address_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    address = db.query(Address).filter(
        Address.id == address_id,
        Address.user_id == current_user.id
    ).first()

    if not address:
        raise HTTPException(status_code=404, detail="Address not found")

    db.delete(address)
    db.commit()

    return {
        "message": "Address deleted successfully"
    }

