from fastapi.testclient import TestClient

from app.main import app, health_check

client = TestClient(app)


def test_app_metadata() -> None:
    assert app.title == "Task & Habit Tracker API"
    assert app.version == "0.1.0"


def test_health_check_function() -> None:
    assert health_check() == {"status": "ok"}


def test_health_endpoint() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_unknown_route_returns_404() -> None:
    assert client.get("/does-not-exist").status_code == 404


def test_health_endpoint_rejects_post() -> None:
    assert client.post("/health").status_code == 405


def test_openapi_documents_health_route() -> None:
    schema = client.get("/openapi.json").json()

    assert "/health" in schema["paths"]
    assert "get" in schema["paths"]["/health"]
