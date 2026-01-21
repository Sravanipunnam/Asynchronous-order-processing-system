from fastapi.testclient import TestClient
from src.app import app

client = TestClient(app)

def test_invalid_payload():
    response = client.post("/api/orders", json={})
    assert response.status_code == 422

def test_invalid_uuid():
    response = client.post(
        "/api/orders",
        json={
            "customer_id": "123",
            "items": [{"product_id": "p1", "quantity": 1}]
        }
    )
    assert response.status_code == 422

def test_valid_payload():
    response = client.post(
        "/api/orders",
        json={
            "customer_id": "550e8400-e29b-41d4-a716-446655440000",
            "items": [{"product_id": "p1", "quantity": 2}]
        }
    )
    assert response.status_code == 202
    assert "order_id" in response.json()
