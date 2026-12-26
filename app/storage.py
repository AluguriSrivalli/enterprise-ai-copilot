
import json
from pathlib import Path

DATA_FILE = Path("data/tickets.json")

def load_tickets() -> list:
    """Load all saved tickets."""

    if not DATA_FILE.exists():
        return []

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            return json.load(file)

    except json.JSONDecodeError as error:
        raise ValueError(
            "Ticket storage contains invalid JSON."
        ) from error

def save_ticket(ticket: dict) -> None:
    """Save a ticket to the JSON file."""

    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

    tickets = load_tickets()

    tickets.append(ticket)

    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(tickets, file, indent=4)


def get_ticket_by_id(ticket_id: int) -> dict | None:
    """Retrieve a ticket using its ID."""

    tickets = load_tickets()

    for ticket in tickets:
        if ticket["ticket_id"] == ticket_id:
            return ticket

    return None


def count_tickets_by_category() -> dict:
    """Count tickets grouped by category."""

    tickets = load_tickets()

    category_counts = {}

    for ticket in tickets:
        category = ticket["category"]

        if category not in category_counts:
            category_counts[category] = 0

        category_counts[category] += 1

    return category_counts



def update_ticket_status(ticket_id: int, new_status: str) -> dict | None:
    """Update the status of an existing ticket."""

    tickets = load_tickets()

    for ticket in tickets:
        if ticket["ticket_id"] == ticket_id:
            ticket["status"] = new_status

            DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

            with DATA_FILE.open("w", encoding="utf-8") as file:
                json.dump(tickets, file, indent=4)

            return ticket

    return None
