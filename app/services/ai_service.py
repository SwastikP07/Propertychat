import re


def extract_field(step, text):

    text = text.strip()
    lower = text.lower()

    # ======================
    # NAME
    # ======================

    if step == "name":

        name = re.sub(
            r"^(my name is|i am|i'm|this is)\s+",
            "",
            lower
        )

        return name.title()


    # ======================
    # PHONE
    # ======================

    elif step == "phone":

        phone = re.fullmatch(
            r"\d{10}",
            text
        )

        if phone:
            return phone.group()

        return None


    # ======================
    # EMAIL
    # ======================

    elif step == "email":

        email = re.fullmatch(
            r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}",
            text
        )

        if email:
            return email.group()

        return None


    # ======================
    # LOCATION
    # ======================

    elif step == "location":

        cities = [

            "gurgaon",
            "gurugram",
            "delhi",
            "new delhi",
            "faridabad",
            "noida",
            "greater noida",
            "ghaziabad",
            "mumbai",
            "pune",
            "bangalore",
            "bengaluru",
            "hyderabad",
            "chennai",
            "kolkata"

        ]

        for city in cities:

            if city in lower:

                if city == "gurugram":
                    return "Gurgaon"

                if city == "bengaluru":
                    return "Bangalore"

                return city.title()

        return None


    # ======================
    # PROPERTY TYPE
    # ======================

    elif step == "property_type":

        property_types = {

            "studio apartment": "Studio Apartment",

            "apartment": "Apartment",

            "flat": "Apartment",

            "villa": "Villa",

            "plot": "Plot",

            "land": "Plot",

            "farmhouse": "Farmhouse",

            "commercial": "Commercial",

            "office": "Commercial",

            "shop": "Commercial",

            "warehouse": "Commercial",

            "penthouse": "Penthouse"

        }

        for keyword, value in property_types.items():

            if keyword in lower:
                return value

        return text.title()


    # ======================
    # BUDGET
    # ======================

    elif step == "budget":

        budget = re.search(

            r"(\d+(\.\d+)?)\s*(l|lac|lakh|lakhs|cr|crore)",

            lower

        )

        if budget:

            amount = budget.group(1)
            unit = budget.group(3).upper()

            return f"{amount} {unit}"

        return None


    # ======================
    # TIMELINE
    # ======================

    elif step == "timeline":

        if "week" in lower:
            return "Short-term"

        if "month" in lower:

            months = re.search(
                r"(\d+)",
                lower
            )

            if months:

                value = int(
                    months.group(1)
                )

                if value <= 3:
                    return "Short-term"

                elif value <= 12:
                    return "Mid-term"

                else:
                    return "Long-term"

            return "Mid-term"

        if "year" in lower:

            years = re.search(
                r"(\d+)",
                lower
            )

            if years:

                value = int(
                    years.group(1)
                )

                if value <= 1:
                    return "Mid-term"

                return "Long-term"

            return "Long-term"

        if "immediately" in lower:
            return "Short-term"

        if "urgent" in lower:
            return "Short-term"

        return None

    return None