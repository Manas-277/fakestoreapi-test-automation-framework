from __future__ import annotations

from typing import Any, Dict, List


def cart_contract_snapshot(data: Dict[str, Any]) -> Dict[str, Any]:
    products = data.get("products", [])
    first_product_keys: List[str] = []
    if isinstance(products, list) and products and isinstance(products[0], dict):
        first_product_keys = sorted(products[0].keys())

    return {
        "type": "object",
        "top_level_keys": sorted(data.keys()),
        "products_item_keys": first_product_keys,
    }
