
import json
from pathlib import Path

DATA_FILE = Path("data/tickets.json")


def save_ticket(ticket: dict) -> None:
    """Save a ticket to the JSON file."""

    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

    tickets = load_tickets()

    tickets.append(ticket)

    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(tickets, file, indent=4)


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
