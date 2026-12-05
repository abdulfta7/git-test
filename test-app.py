import pytest
from app import ITEMS, app, multiply


@pytest.fixture(autouse=True)
def reset_items():
    ITEMS.clear()
    yield
    ITEMS.clear()


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_multiply():
    assert multiply(3, 4) == 12
    assert multiply(-2, 5) == -10


def test_multiply_endpoint(client):
    response = client.get("/multiply/3/5")
    assert response.status_code == 200
    assert response.get_json() == {"product": 15}


def test_items_create_and_list(client):
    create_resp = client.post("/items", json={"name": "Deploy container"})
    assert create_resp.status_code == 201
    assert create_resp.get_json() == {"id": 1, "name": "Deploy container"}

    list_resp = client.get("/items")
    assert list_resp.status_code == 200
    assert list_resp.get_json() == {"items": [{"id": 1, "name": "Deploy container"}]}


def test_items_missing_name_returns_400(client):
    resp = client.post("/items", json={})
    assert resp.status_code == 400
    assert resp.get_json() == {"error": "name is required"}