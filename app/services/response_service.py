def generate_reply(category):

    if category == "HOT":
        return "We found suitable options. Scheduling a visit."

    if category == "WARM":
        return "Can you confirm your timeline?"

    return "Thanks, we'll get back to you."