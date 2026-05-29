import pytest

from utils.validators import PRODUCT_SCHEMA, validate_schema


@pytest.mark.api
def test_get_all_products(api_client):
    response = api_client.get("/products")

    assert response.status_code == 200, response.text

    data = api_client.safe_json(response)
    assert isinstance(data, list), response.text
    assert len(data) > 0

    first_product = data[0]
    assert isinstance(first_product, dict)
    validate_schema(first_product, PRODUCT_SCHEMA)


@pytest.mark.api
def test_get_product_by_id(api_client):
    response = api_client.get("/products/1")

    assert response.status_code == 200, response.text

    data = api_client.safe_json(response)
    assert isinstance(data, dict), response.text
    validate_schema(data, PRODUCT_SCHEMA)
    assert data["id"] == 1


@pytest.mark.api
@pytest.mark.parametrize("product_id", [1, 2, 3])
def test_get_product_by_id_is_data_driven(api_client, product_id):
    response = api_client.get(f"/products/{product_id}")

    assert response.status_code == 200, response.text

    data = api_client.safe_json(response)
    assert isinstance(data, dict), response.text
    validate_schema(data, PRODUCT_SCHEMA)
    assert data["id"] == product_id
