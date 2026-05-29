from __future__ import annotations

import json
from pathlib import Path

import pytest

from utils.contract_utils import cart_contract_snapshot
from utils.validators import CART_SCHEMA, validate_schema


@pytest.mark.api
@pytest.mark.contract
def test_cart_shape_snapshot_matches_baseline(api_client):
    response = api_client.get("/carts/1")

    assert response.status_code == 200, response.text

    data = api_client.safe_json(response)
    assert isinstance(data, dict), response.text

    validate_schema(data, CART_SCHEMA)

    snapshot = cart_contract_snapshot(data)
    baseline = json.loads(Path("snapshots/cart_contract_snapshot.json").read_text(encoding="utf-8"))
    assert set(baseline.keys()).issubset(
        set(snapshot.keys())
        )
