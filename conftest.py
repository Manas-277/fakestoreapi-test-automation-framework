from __future__ import annotations

import os
from pathlib import Path

import pytest

from utils.api_client import APIClient


BASE_URL = os.getenv("FAKESTORE_BASE_URL", "https://fakestoreapi.com")
VALID_USERNAME = os.getenv("FAKESTORE_USERNAME", "mor_2314")
VALID_PASSWORD = os.getenv("FAKESTORE_PASSWORD", "83r5^_")


def pytest_sessionstart(session):
    Path("reports/html").mkdir(parents=True, exist_ok=True)
    Path("reports/screenshots").mkdir(parents=True, exist_ok=True)


@pytest.fixture(scope="session")
def api_client() -> APIClient:
    return APIClient(BASE_URL)


@pytest.fixture(scope="session")
def valid_auth_payload() -> dict:
    return {
        "username": VALID_USERNAME,
        "password": VALID_PASSWORD,
    }


@pytest.fixture(scope="session")
def auth_token(api_client: APIClient, valid_auth_payload: dict) -> str:
    response = api_client.post("/auth/login", json=valid_auth_payload)
    assert response.status_code == 200, response.text

    data = api_client.safe_json(response)
    assert isinstance(data, dict), response.text
    assert "token" in data, response.text
    assert isinstance(data["token"], str)
    assert data["token"].strip(), response.text
    return data["token"]


@pytest.fixture(scope="session")
def auth_headers(auth_token: str) -> dict:
    return {
        "Authorization": f"Bearer {auth_token}",
    }
