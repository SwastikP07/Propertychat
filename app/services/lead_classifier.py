def classify_lead(data):

    score = 0

    if data.location:
        score += 1

    if data.property_type:
        score += 1

    if data.budget:
        score += 1

    if data.timeline:

        if data.timeline == "Short-term":
            score += 2
        else:
            score += 1

    if score >= 5:
        return "HOT"

    elif score >= 3:
        return "WARM"

    return "COLD"