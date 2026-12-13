from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root_returns_welcome_message() -> None:
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to the DocuGuard API."}


def test_health_returns_application_health() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "healthy",
        "service": "DocuGuard API",
        "version": "0.1.0",
    }


def test_application_metadata() -> None:
    assert app.title == "DocuGuard API"
    assert app.version == "0.1.0"
    assert app.description == (
        "API for analyzing related documents and identifying inconsistencies "
        "with semantic, temporal, and source-provenance context."
    )
