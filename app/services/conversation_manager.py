conversation_steps = [
    "name",
    "phone",
    "email",
    "location",
    "property_type",
    "budget",
    "timeline"
]

questions = {

    "name":
    "Welcome to Binny Kakkar & Associates. What's your name?",

    "phone":
    "Please share your phone number.",

    "email":
    "What's your email address?",

    "location":
    "Which city are you looking in?",

    "property_type":
    "What type of property are you interested in? (Apartment / Villa / Plot / Commercial)",

    "budget":
    "What's your budget range?",

    "timeline":
    "When are you planning to purchase?"
}


def get_next_step(current):

    index = conversation_steps.index(current)

    if index + 1 < len(conversation_steps):
        return conversation_steps[index+1]

    return None