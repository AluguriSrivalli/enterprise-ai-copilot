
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
