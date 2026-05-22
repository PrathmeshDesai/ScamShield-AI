from fastapi import FastAPI
from pydantic import BaseModel

from scam_detector import detect_scam
from whatsapp_alert import send_whatsapp_alert

app = FastAPI()

class Message(BaseModel):
    message: str

@app.post("/scan")
def scan_message(msg: Message):

    result = detect_scam(msg.message)

    # Send WhatsApp alert
    send_whatsapp_alert(
        f"""
🚨 Scam Alert

Message:
{msg.message}

Analysis:
{result}
"""
    )

    return {
        "analysis": result
    }