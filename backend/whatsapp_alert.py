from twilio.rest import Client

from dotenv import load_dotenv
from pathlib import Path

import os

BASE_DIR = Path(__file__).resolve().parent.parent

env_path = BASE_DIR / ".env"

load_dotenv(dotenv_path=env_path)

client = Client(
    os.getenv("TWILIO_ACCOUNT_SID"),
    os.getenv("TWILIO_AUTH_TOKEN")
)

def send_whatsapp_alert(message):

    client.messages.create(

        body=message,

        from_=os.getenv("TWILIO_WHATSAPP_NUMBER"),

        to=os.getenv("YOUR_WHATSAPP_NUMBER")
    )