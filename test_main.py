from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"


def test_get_products():
    response = client.get("/products")
    assert response.status_code == 200
    data = response.json()
    assert data["count"] == 2
    assert len(data["products"]) == 2
