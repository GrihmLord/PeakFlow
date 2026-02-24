import os
from twilio.rest import Client
from typing import Dict, Any

TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
TWILIO_PHONE_NUMBER = os.getenv("TWILIO_PHONE_NUMBER")

client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN) if TWILIO_ACCOUNT_SID else None

def send_sms(to_number: str, message: str):
    if not client:
        print(f"Twilio not configured. Message to {to_number}: {message}")
        return
    message = client.messages.create(
        body=message,
        from_=TWILIO_PHONE_NUMBER,
        to=to_number
    )
    return message.sid

def initiate_call(to_number: str, url: str):
    if not client:
        print(f"Twilio not configured. Call to {to_number} using XML at {url}")
        return
    call = client.calls.create(
        url=url,
        to=to_number,
        from_=TWILIO_PHONE_NUMBER
    )
    return call.sid
