from fastapi import APIRouter
from pydantic import BaseModel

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


# ================= START CHAT =================

@router.get("/start-chat")
def start_chat():

    db = SessionLocal()

    # remove unfinished old conversation
    existing = (
        db.query(Lead)
        .filter(Lead.category == None)
        .first()
    )

    if existing:
        db.delete(existing)
        db.commit()

    # create new conversation immediately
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



# ================= CHAT LOGIC =================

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

            "response":response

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