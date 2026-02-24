import os
import stripe
from typing import Dict, Any

stripe.api_key = os.getenv("STRIPE_SECRET_KEY")

def create_payment_link(amount: int, currency: str = "usd", description: str = "Roofing Deposit"):
    # amount in cents
    product = stripe.Product.create(name=description)
    price = stripe.Price.create(
        unit_amount=amount,
        currency=currency,
        product=product.id,
    )
    payment_link = stripe.PaymentLink.create(line_items=[{"price": price.id, "quantity": 1}])
    return payment_link.url

def verify_webhook(payload: str, sig_header: str):
    endpoint_secret = os.getenv("STRIPE_WEBHOOK_SECRET")
    try:
        event = stripe.Webhook.construct_event(payload, sig_header, endpoint_secret)
        return event
    except Exception as e:
        raise e
