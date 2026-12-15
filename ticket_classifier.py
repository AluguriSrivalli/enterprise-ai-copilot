
"""
Enterprise AI Support Copilot
Day 2: Professional Python Coding
"""

# Ticket configuration
TICKET_ID_START = 1002


def get_customer_name():
    """Collect and validate customer name."""

    while True:
        name = input("Enter customer name: ").strip()

        if name:
            return name

        print("Error: Customer name cannot be empty.")


def get_ticket_description():
    """Collect and validate ticket description."""

    while True:
        description = input("Describe your issue: ").strip()

        if description:
            return description

        print("Error: Ticket description cannot be empty.")


def classify_ticket(description: str) -> str:
    """Classify a ticket based on keywords."""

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
            "product", "features", "pricing"
        ]):
            return "Product Inquiry"

    elif any(word in ticket for word in [
        "error", "bug", "crash", "slow"
    ]):
        return "Technical Issue"

    else:
        return "General Inquiry"


def determine_priority(description: str) -> str:
    """Determine ticket priority using simple rules."""

    ticket = description.lower()

    if any(word in ticket for word in [
        "urgent", "critical", "system down", "security breach", "outage"
    ]):
        return "High"

    elif any(word in ticket for word in [
        "unable", "failed", "not working", "blocked"
    ]):
        return "Medium"

    else:
        return "Low"


def create_ticket(ticket_id: int, customer_name: str,
                  description: str) -> dict:
    """Create a structured ticket record."""

    category = classify_ticket(description)
    priority = determine_priority(description)

    ticket = {
        "ticket_id": ticket_id,
        "customer_name": customer_name,
        "description": description,
        "category": category,
        "priority": priority,
        "status": "Open",
        "assigned_to": "Support Team"
    }

    return ticket


def display_ticket(ticket: dict) -> None:
    """Display ticket information."""

    print("\n========== TICKET SUMMARY ==========")

    for key, value in ticket.items():
        print(f"{key.replace('_', ' ').title()}: {value}")

    print("====================================")


def main():
    """Main application entry point."""

    print("====================================")
    print(" ENTERPRISE SUPPORT TICKET SYSTEM")
    print("====================================")

    try:
        customer_name = get_customer_name()
        description = get_ticket_description()

        ticket = create_ticket(
            TICKET_ID_START,
            customer_name,
            description
        )

        display_ticket(ticket)

    except KeyboardInterrupt:
        print("\nTicket creation cancelled by user.")


if __name__ == "__main__":
    main()
