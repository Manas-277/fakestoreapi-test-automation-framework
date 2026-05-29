import pytest

from utils.validators import CART_SCHEMA, validate_schema


@pytest.mark.api
def test_get_all_carts(api_client):
    response = api_client.get("/carts")

    assert response.status_code == 200, response.text

    data = api_client.safe_json(response)
    assert isinstance(data, list), response.text
    assert len(data) > 0

    first_cart = data[0]
    assert isinstance(first_cart, dict)
    validate_schema(first_cart, CART_SCHEMA)


@pytest.mark.api
def test_get_cart_by_id(api_client):
    response = api_client.get("/carts/1")

    assert response.status_code == 200, response.text

    data = api_client.safe_json(response)
    assert isinstance(data, dict), response.text
    validate_schema(data, CART_SCHEMA)
    assert data["id"] == 1
    assert isinstance(data["products"], list)


@pytest.mark.api
def test_create_cart_positive(api_client):
    payload = {
        "userId": 1,
        "products": [
            {"productId": 1, "quantity": 2},
        ],
    }

    response = api_client.post("/carts", json=payload)

    assert response.status_code in (200, 201), response.text

    data = api_client.safe_json(response)
    assert isinstance(data, dict), response.text
    assert data["userId"] == payload["userId"]
    assert isinstance(data["products"], list)
    assert data["products"][0]["productId"] == 1
    assert data["products"][0]["quantity"] == 2


@pytest.mark.api
def test_update_existing_cart(api_client):
    payload = {
        "userId": 1,
        "products": [
            {"productId": 1, "quantity": 3},
        ],
    }

    response = api_client.put("/carts/1", json=payload)

    assert response.status_code in (200, 201), response.text

    data = api_client.safe_json(response)
    assert isinstance(data, dict), response.text
    assert data.get("id") == 1
    assert data["userId"] == payload["userId"]
    validate_schema(data, CART_SCHEMA)


@pytest.mark.api
def test_delete_existing_cart(api_client):
    response = api_client.delete("/carts/1")

    assert response.status_code in (200, 204), response.text


@pytest.mark.api
def test_get_nonexistent_cart_returns_empty_or_not_found(api_client):
    response = api_client.get("/carts/999999")

    assert response.status_code in (200, 404), response.text

    data = api_client.safe_json(response)
    if response.status_code == 200:
        assert data in (None, {}, [], "")


@pytest.mark.api
@pytest.mark.parametrize("product_id", [1, 2, 3])
def test_create_cart_with_multiple_product_ids(api_client, product_id):
    payload = {
        "userId": 1,
        "products": [
            {"productId": product_id, "quantity": 1},
        ],
    }

    response = api_client.post("/carts", json=payload)

    assert response.status_code in (200, 201), response.text

    data = api_client.safe_json(response)
    assert isinstance(data, dict), response.text
    assert data["products"][0]["productId"] == product_id
    assert data["products"][0]["quantity"] == 1
