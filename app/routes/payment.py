import stripe

from fastapi import APIRouter, Depends, HTTPException, Request

from sqlalchemy.orm import Session

from app.database import get_db
from app.models.order import Order
from app.models.user import User
from app.services.auth_service import get_current_user
from app.config import STRIPE_SECRET_KEY
from app.config import STRIPE_WEBHOOK_SECRET

stripe.api_key = STRIPE_SECRET_KEY
print("Stripe Key:", STRIPE_SECRET_KEY)

router = APIRouter(
    prefix="/payment",
    tags=["Payment"]
)

@router.post("/create-session/{order_id}")
def create_payment_session(
    order_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    order = db.query(Order).filter(
        Order.id == order_id,
        Order.user_id == current_user.id
    ).first()

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    session = stripe.checkout.Session.create(

        payment_method_types=["card"],

        line_items=[
            {
                "price_data": {
                    "currency": "usd",

                    "product_data": {
                        "name": f"Order #{order.id}"
                    },

                    "unit_amount": int(order.total * 100),
                },

                "quantity": 1,
            }
        ],

        mode="payment",

        success_url="http://localhost:8000/payment/success",



        cancel_url="http://localhost:8000/payment/cancel",

        metadata={
            "order_id": order.id
        }
    )

    order.stripe_session_id = session.id


    db.commit()
    db.refresh(order)

    return {
        "checkout_url": session.url
    }


@router.get("/success")
def payment_success():
    return {
        "message": "Payment Successful"
    }

@router.get("/cancel")
def payment_cancel():
    return {
        "message": "Payment Cancelled"
    }


@router.post("/webhook")
async def stripe_webhook(
    request: Request,
    db: Session = Depends(get_db)
):
    print("========== WEBHOOK HIT ==========")

    payload = await request.body()
    sig_header = request.headers.get("stripe-signature")

    try:
        event = stripe.Webhook.construct_event(
            payload,
            sig_header,
            STRIPE_WEBHOOK_SECRET
        )

        print("Event:", event["type"])

    except ValueError:
        print("Invalid payload")
        raise HTTPException(status_code=400, detail="Invalid payload")

    except stripe.error.SignatureVerificationError:
        print("Invalid signature")
        raise HTTPException(status_code=400, detail="Invalid signature")

    if event["type"] == "checkout.session.completed":
        print("Checkout completed!")

        session = event["data"]["object"]
        print(session["metadata"])

        order_id = session["metadata"]["order_id"]

        order = db.query(Order).filter(Order.id == int(order_id)).first()

        if order:
            print("Before:", order.status)

            order.status = "Paid"
            order.payment_intent = session.payment_intent

            db.add(order)
            db.commit()
            db.refresh(order)


            print("Order Status:", order.status)
            print("Payment Intent:", order.payment_intent)

            print("After:", order.status)

            print("Order updated successfully")

    return {"received": True}