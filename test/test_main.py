from fastapi.testclient import TestClient

from main import app


client = TestClient(app)


def test_list_menu():
    response = client.get("/menu/")

    assert response.status_code == 200
    assert response.json() == {
        "menu": ["Chocolate Cake", "Vanilla Ice Cream", "Strawberry Tart"]
    }


def test_search_menu_with_all_filters():
    response = client.get(
        "/search/",
        params={
            "q": "cake",
            "category": "dessert",
            "max_price": 20.5,
            "vegan": True,
        },
    )

    assert response.status_code == 200
    assert response.json() == {
        "query": "cake",
        "category": "dessert",
        "max_price": 20.5,
        "vegan": True,
    }


def test_search_menu_rejects_short_query():
    response = client.get("/search/", params={"q": "ca"})

    assert response.status_code == 422


def test_create_customer():
    response = client.post(
        "/customers/",
        json={
            "name": "Alice",
            "email": "alice@example.com",
            "password": "secure123",
        },
    )

    assert response.status_code == 201
    assert response.json() == {
        "id": 7,
        "name": "Alice",
        "email": "alice@example.com",
    }


def test_create_customer_rejects_short_password():
    response = client.post(
        "/customers/",
        json={
            "name": "Alice",
            "email": "alice@example.com",
            "password": "short",
        },
    )

    assert response.status_code == 422


def test_read_menu_item():
    response = client.get("/menu/1")

    assert response.status_code == 200
    assert response.json() == {
        "id": 1,
        "name": "Chocolate Cake",
        "price": 18.0,
    }
