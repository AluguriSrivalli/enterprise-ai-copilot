
import pytest

from fastapi.testclient import TestClient

import app.storage as storage
from api import app


@pytest.fixture
def client(tmp_path, monkeypatch):
    test_file = tmp_path / "tickets.json"

    monkeypatch.setattr(
        storage,
        "DATA_FILE",
        test_file
    )

    with TestClient(app) as test_client:
        yield test_client


def test_health_endpoint(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_create_ticket(client):
    response = client.post(
        "/tickets",
        json={
            "customer_name": "Valli",
            "description": "My payment failed"
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert data["customer_name"] == "Valli"
    assert data["category"] == "Billing"
    assert data["priority"] == "Medium"


def test_list_tickets(client):
    client.post(
        "/tickets",
        json={
            "customer_name": "Valli",
            "description": "My payment failed"
        }
    )

    response = client.get("/tickets")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_ticket(client):
    created = client.post(
        "/tickets",
        json={
            "customer_name": "Valli",
            "description": "My password is not working"
        }
    )

    ticket_id = created.json()["ticket_id"]

    response = client.get(f"/tickets/{ticket_id}")

    assert response.status_code == 200
    assert response.json()["ticket_id"] == ticket_id


def test_ticket_not_found(client):
    response = client.get("/tickets/999999")

    assert response.status_code == 404


def test_update_ticket_status(client):
    created = client.post(
        "/tickets",
        json={
            "customer_name": "Valli",
            "description": "My payment failed"
        }
    )

    ticket_id = created.json()["ticket_id"]

    response = client.patch(
        f"/tickets/{ticket_id}",
        json={"status": "Resolved"}
    )

    assert response.status_code == 200
    assert response.json()["status"] == "Resolved"


def test_invalid_ticket_request(client):
    response = client.post(
        "/tickets",
        json={
            "customer_name": "",
            "description": "My payment failed"
        }
    )

    assert response.status_code == 422


def test_invalid_ticket_status(client):
    created = client.post(
        "/tickets",
        json={
            "customer_name": "Valli",
            "description": "My payment failed"
        }
    )

    ticket_id = created.json()["ticket_id"]

    response = client.patch(
        f"/tickets/{ticket_id}",
        json={"status": "Waiting"}
    )

    assert response.status_code == 422
