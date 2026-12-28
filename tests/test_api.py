
def test_health_endpoint(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_create_ticket(client, auth_headers):
    payload = {
        "customer_name": "John",
        "description": "My payment failed and I need a refund",
    }

    response = client.post(
        "/tickets",
        json=payload,
        headers=auth_headers,
    )

    assert response.status_code == 201

    data = response.json()

    assert data["customer_name"] == "John"
    assert data["category"] == "Billing"
    assert data["priority"] in ["High", "Medium", "Low"]
    assert data["status"] == "Open"
    assert data["ticket_id"] is not None


def test_get_ticket(client, auth_headers):
    payload = {
        "customer_name": "Alice",
        "description": "My account login is not working",
    }

    create_response = client.post(
        "/tickets",
        json=payload,
        headers=auth_headers,
    )

    ticket_id = create_response.json()["ticket_id"]

    response = client.get(
        f"/tickets/{ticket_id}",
        headers=auth_headers,
    )

    assert response.status_code == 200
    assert response.json()["ticket_id"] == ticket_id
    assert response.json()["customer_name"] == "Alice"


def test_update_ticket_status(client, auth_headers):
    payload = {
        "customer_name": "David",
        "description": "The application is crashing",
    }

    create_response = client.post(
        "/tickets",
        json=payload,
        headers=auth_headers,
    )

    ticket_id = create_response.json()["ticket_id"]

    response = client.patch(
        f"/tickets/{ticket_id}",
        json={"status": "Resolved"},
        headers=auth_headers,
    )

    assert response.status_code == 200
    assert response.json()["status"] == "Resolved"


def test_missing_ticket_returns_404(client, auth_headers):
    response = client.get(
        "/tickets/999999",
        headers=auth_headers,
    )

    assert response.status_code == 404


def test_missing_api_key_returns_401(client):
    response = client.get("/tickets")

    assert response.status_code == 401
