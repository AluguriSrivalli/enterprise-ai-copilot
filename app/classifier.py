
def classify_ticket(description: str) -> str:
    """Classify a customer support ticket."""

    ticket = description.lower()

    if any(word in ticket for word in [
        "payment", "billing", "invoice", "refund"
    ]):
        return "Billing"

    elif any(word in ticket for word in [
        "login", "password", "account"
    ]):
        return "Account Access"

    elif any(word in ticket for word in [
        "error", "bug", "crash", "slow", "outage"
    ]):
        return "Technical Issue"

    elif any(word in ticket for word in [
        "product", "features", "pricing"
    ]):
        return "Product Inquiry"

    else:
        return "General Inquiry"


def determine_priority(description: str) -> str:
    """Determine ticket priority."""

    ticket = description.lower()

    if any(word in ticket for word in [
        "urgent", "critical", "system down",
        "security breach", "outage"
    ]):
        return "High"

    elif any(word in ticket for word in [
        "unable", "failed", "not working", "blocked"
    ]):
        return "Medium"

    return "Low"
