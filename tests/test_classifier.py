import pytest

from app.ticket_service import create_ticket
import app.storage as storage
from app.classifier import (
    classify_ticket,
    determine_priority
)


def test_billing_classification():
    assert classify_ticket("My payment failed") == "Billing"


def test_account_access_classification():
    assert classify_ticket("I forgot my password") == "Account Access"


def test_technical_classification():
    assert classify_ticket("Application crashed") == "Technical Issue"


def test_general_classification():
    assert classify_ticket("What are your business hours?") == "General Inquiry"


def test_high_priority():
    assert determine_priority("Urgent system outage") == "High"


def test_medium_priority():
    assert determine_priority("My payment failed") == "Medium"


def test_low_priority():
    assert determine_priority("I have a general question") == "Low"


def test_empty_customer_name():
    with pytest.raises(ValueError):
        create_ticket(
            1001,
            "",
            "My payment failed"
        )


def test_empty_ticket_description():
    with pytest.raises(ValueError):
        create_ticket(
            1002,
            "Valli",
            ""
        )


def test_customer_name_with_spaces():
    with pytest.raises(ValueError):
        create_ticket(
            1003,
            "   ",
            "My payment failed"
        )


def test_ticket_description_with_spaces():
    with pytest.raises(ValueError):
        create_ticket(
            1004,
            "Valli",
            "   "
        )


def test_ticket_persistence(tmp_path, monkeypatch):
    # Use a temporary JSON file for this test
    test_file = tmp_path / "tickets.json"

    monkeypatch.setattr(
        storage,
        "DATA_FILE",
        test_file
    )

    # Create a ticket
    ticket = create_ticket(
        2001,
        "Valli",
        "My payment failed"
    )

    # Save the ticket
    storage.save_ticket(ticket)

    # Load the tickets
    saved_tickets = storage.load_tickets()

    # Verify the ticket was saved
    assert len(saved_tickets) == 1

    assert saved_tickets[0]["ticket_id"] == 2001

    assert saved_tickets[0]["customer_name"] == "Valli"

    # Verify retrieval by ID
    retrieved_ticket = storage.get_ticket_by_id(2001)

    assert retrieved_ticket is not None

    assert retrieved_ticket["category"] == "Billing"
