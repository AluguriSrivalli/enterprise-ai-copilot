
from app.classifier import classify_ticket, determine_priority
from datetime import datetime, timezone

def create_ticket(
    ticket_id: int,
    customer_name: str,
    description: str
) -> dict:
    """Create a structured support ticket."""

    customer_name = customer_name.strip()
    description = description.strip()

    if not customer_name:
        raise ValueError("Customer name cannot be empty.")

    if not description:
        raise ValueError("Ticket description cannot be empty.")

    return {
        "ticket_id": ticket_id,
        "customer_name": customer_name,
        "description": description,
        "category": classify_ticket(description),
        "priority": determine_priority(description),
        "status": "Open",
        "created_at": datetime.now(timezone.utc).isoformat()
    }
