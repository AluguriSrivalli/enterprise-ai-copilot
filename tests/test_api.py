import pytest
from fastapi.testclient import TestClient

from api import app


@pytest.fixture
def client(monkeypatch):
    monkeypatch.setenv("COPILOT_API_KEY", "test-secret-key")

    return TestClient(
        app,
        headers={"X-API-Key": "test-secret-key"},
    )

def test_list_tickets_returns_paginated_response(client):
    response = client.get("/tickets")

    assert response.status_code == 200

    data = response.json()
    assert "total" in data
    assert "skip" in data
    assert "limit" in data
    assert "tickets" in data


def test_list_tickets_rejects_invalid_limit(client):
    response = client.get("/tickets?limit=500")

    assert response.status_code == 422


def test_list_tickets_rejects_invalid_skip(client):
    response = client.get("/tickets?skip=-1")

    assert response.status_code == 422

def test_api_rejects_missing_key(monkeypatch):
    monkeypatch.setenv("COPILOT_API_KEY", "test-secret-key")

    client_without_key = TestClient(app)
    response = client_without_key.get("/tickets")

    assert response.status_code == 401