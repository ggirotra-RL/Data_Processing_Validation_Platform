"""API smoke tests that exercise the root and health endpoints."""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root_endpoint() -> None:
    """Confirm the service root returns the expected metadata payload."""
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["service"] == "data-platform"


def test_health_endpoint() -> None:
    """Confirm the health endpoint responds with an operational status."""
    response = client.get("/api/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}
