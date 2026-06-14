from app.models.lead_model import SessionLocal, Lead

def save_lead(message, data, category):

    db = SessionLocal()

    lead = Lead(
        message=message,
        budget=data.get("budget"),
        location=data.get("location"),
        property_type=data.get("property_type"),
        timeline=data.get("timeline"),
        category=category
    )

    db.add(lead)
    db.commit()
    db.close()