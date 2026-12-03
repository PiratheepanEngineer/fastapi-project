from fastapi.testclient import TestClient

from main import app


client = TestClient(app)


def test_get_orders():
    response = client.get("/orders/")

    assert response.status_code == 200
    assert response.json() == {"message": "Get all orders"}


def test_create_order():
    response = client.post("/orders/")

    assert response.status_code == 200
    assert response.json() == {"message": "Order created"}
