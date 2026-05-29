import pytest

from utils.validators import AUTH_SCHEMA, validate_schema


@pytest.mark.api
def test_login_with_valid_credentials_returns_token(api_client):

    payload = {
        "username": "mor_2314",
        "password": "83r5^_"
    }

    response = api_client.post(
        "/auth/login",
        json=payload
    )

    assert response.ok

    data = response.json()

    assert "token" in data
    assert isinstance(data["token"], str)
    assert len(data["token"]) > 0


@pytest.mark.api
def test_login_with_invalid_credentials_returns_error(api_client):
    response = api_client.post(
        "/auth/login",
        json={
            "username": "invalid_user",
            "password": "invalid_password",
        },
    )

    assert response.status_code in (400, 401), response.text

    data = api_client.safe_json(response)
    if isinstance(data, dict):
        assert "error" in data or "message" in data or "token" not in data
    else:
        assert response.text.strip()
