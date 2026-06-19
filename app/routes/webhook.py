from fastapi import APIRouter
from pydantic import BaseModel
import re

from app.models.lead_model import SessionLocal, Lead
from app.services.ai_service import extract_field
from app.services.conversation_manager import (
    questions,
    get_next_step
)
from app.services.lead_classifier import classify_lead


router = APIRouter()


class Message(BaseModel):
    message: str


def clean_name(text):

    text = text.strip()

    patterns = [

        r"^(?:hi|hello|hey)?\s*(?:i am|i'm|my name is)\s+(.+)$",

    ]

    for pattern in patterns:

        match = re.search(
            pattern,
            text,
            re.IGNORECASE
        )

        if match:

            return match.group(1).strip().title()

    return text.title()


@router.get("/start-chat")
def start_chat():

    db = SessionLocal()

    existing = (
        db.query(Lead)
        .filter(Lead.category == None)
        .first()
    )

    if existing:
        db.delete(existing)
        db.commit()

    lead = Lead()

    lead.current_step = "name"

    db.add(lead)

    db.commit()

    db.close()

    return {

        "response":
        """Welcome to Binny Kakkar & Associates

I'm here to help you find the right property.

May I know your name?"""

    }

@router.post("/webhook")
def webhook(msg: Message):

    db = SessionLocal()

    lead = (

        db.query(Lead)

        .filter(
            Lead.category == None
        )

        .first()

    )

    if not lead:

        db.close()

        return {
            "response":
            "Please refresh chat."
        }

    current = lead.current_step

    value = extract_field(
        current,
        msg.message
    )

    if not value:

        db.close()

        return {

            "response":

            f"Sorry, I couldn't understand.\n\n{questions[current]}"

        }

    # Clean name
    if current == "name":

        value = clean_name(value)

    setattr(
        lead,
        current,
        value
    )

    next_step = get_next_step(
        current
    )

    if not next_step:

        lead.category = classify_lead(
            lead
        )

        db.commit()

        response = f"""

Thanks {lead.name}, we received your details. We will contact you shortly on {lead.phone}. Look out for any mails at {lead.email}.

"""

        db.close()

        return {

            "response": response

        }

    lead.current_step = next_step

    db.commit()

    response = questions[
        next_step
    ]

    db.close()

    return {

        "response":
        response

    }