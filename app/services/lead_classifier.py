def classify_lead(data):

    score = 0

    if data.location:
        score += 1

    if data.property_type:
        score += 1

    if data.budget:

        budget = data.budget.lower()

        if "cr" in budget:
            score += 2

        elif "l" in budget:
            score += 1

    if data.timeline:

        if data.timeline == "Short-term":
            score += 3

        elif data.timeline == "Mid-term":
            score += 2

        else:
            score += 1

    if score >= 7:
        return "HOT"

    elif score >= 5:
        return "WARM"

    return "COLD"