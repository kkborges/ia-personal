"""
API Tests
"""
import pytest
from fastapi.testclient import TestClient


@pytest.fixture
def client():
    """Create test client"""
    from main import app
    return TestClient(app)


def test_root_endpoint(client):
    """Test root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "name" in data
    assert data["name"] == "IA Personal Assistant"


def test_health_endpoint(client):
    """Test health check endpoint"""
    response = client.get("/health")
    assert response.status_code in [200, 503]
    data = response.json()
    assert "status" in data


def test_status_endpoint(client):
    """Test status endpoint"""
    response = client.get("/api/v1/status")
    assert response.status_code == 200
    data = response.json()
    assert "status" in data
    assert "state" in data


def test_state_change(client):
    """Test state change endpoint"""
    response = client.post(
        "/api/v1/state",
        json={"state": "listening"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True


def test_routines_endpoint(client):
    """Test routines endpoint"""
    response = client.get("/api/v1/routines")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)


def test_invalid_state(client):
    """Test invalid state change"""
    response = client.post(
        "/api/v1/state",
        json={"state": "invalid_state"}
    )
    assert response.status_code == 400


def test_cors_headers(client):
    """Test CORS headers"""
    response = client.options("/api/v1/status")
    assert "access-control-allow-origin" in response.headers


def test_security_headers(client):
    """Test security headers"""
    response = client.get("/")
    assert "x-content-type-options" in response.headers
    assert response.headers["x-content-type-options"] == "nosniff"
