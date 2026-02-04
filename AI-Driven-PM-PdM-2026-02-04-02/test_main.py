import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_health_check_status_code():
    response = client.get("/health")
    assert response.status_code == 200


def test_health_check_response_structure():
    response = client.get("/health")
    data = response.json()

    assert "status" in data
    assert "timestamp" in data
    assert "service" in data
    assert "version" in data


def test_health_check_response_values():
    response = client.get("/health")
    data = response.json()

    assert data["status"] == "healthy"
    assert data["service"] == "API Server"
    assert data["version"] == "1.0.0"
    assert isinstance(data["timestamp"], str)


def test_health_check_content_type():
    response = client.get("/health")
    assert response.headers["content-type"] == "application/json"


def test_health_check_timestamp_format():
    from datetime import datetime
    response = client.get("/health")
    data = response.json()

    try:
        datetime.fromisoformat(data["timestamp"])
    except ValueError:
        pytest.fail("Timestamp is not in valid ISO 8601 format")
