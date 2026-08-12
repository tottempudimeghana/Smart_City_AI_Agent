import re


def analyze_complaint(complaint):

    text = complaint.lower()

    # ---------------- CATEGORY DETECTION ---------------- #

    if any(word in text for word in [
        "road", "pothole", "street", "bridge", "footpath"
    ]):
        category = "Roads"
        department = "Road Maintenance Department"

    elif any(word in text for word in [
        "garbage", "waste", "trash", "dustbin", "sanitation"
    ]):
        category = "Garbage"
        department = "Sanitation Department"

    elif any(word in text for word in [
        "streetlight", "street light", "lamp", "electricity", "light"
    ]):
        category = "Streetlights"
        department = "Electrical Department"

    elif any(word in text for word in [
        "water", "pipeline", "tap", "drinking water"
    ]):
        category = "Water Supply"
        department = "Water Supply Department"

    elif any(word in text for word in [
        "traffic", "signal", "congestion", "vehicle", "accident"
    ]):
        category = "Traffic"
        department = "Traffic Management Department"

    else:
        category = "General"
        department = "General Municipal Department"

    # ---------------- PRIORITY DETECTION ---------------- #

    if any(word in text for word in [
        "accident",
        "dangerous",
        "emergency",
        "life threatening",
        "fire",
        "flood"
    ]):
        priority = "CRITICAL"

    elif any(word in text for word in [
        "urgent",
        "overflowing",
        "no water",
        "blocked",
        "unsafe",
        "many days"
    ]):
        priority = "HIGH"

    elif any(word in text for word in [
        "broken",
        "damaged",
        "not working",
        "problem"
    ]):
        priority = "MEDIUM"

    else:
        priority = "LOW"

    # ---------------- LOCATION EXTRACTION ---------------- #

    location = "Location not specified"

    location_patterns = [
        r"near ([a-zA-Z0-9\s]+)",
        r"at ([a-zA-Z0-9\s]+)",
        r"in ([a-zA-Z0-9\s]+)"
    ]

    for pattern in location_patterns:

        match = re.search(pattern, text)

        if match:

            location = match.group(1).strip()

            break

    # ---------------- AI ANALYSIS ---------------- #

    analysis = (
        f"The complaint has been identified as a {category.lower()} issue. "
        f"The system classified its priority as {priority.lower()} "
        f"and assigned it to the {department}."
    )

    # ---------------- RECOMMENDATION ---------------- #

    if category == "Roads":

        action = "Inspect the road condition and schedule repair work."

    elif category == "Garbage":

        action = "Dispatch the sanitation team for immediate waste collection."

    elif category == "Streetlights":

        action = "Send the electrical maintenance team to inspect and repair the light."

    elif category == "Water Supply":

        action = "Inspect the water supply system and restore service."

    elif category == "Traffic":

        action = "Analyze the traffic situation and take appropriate traffic management action."

    else:

        action = "Forward the complaint to the appropriate municipal department for investigation."

    return {
        "category": category,
        "priority": priority,
        "department": department,
        "location": location,
        "ai_analysis": analysis,
        "recommended_action": action,
        "status": "Pending"
    }