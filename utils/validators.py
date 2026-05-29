from __future__ import annotations

from typing import Any, Dict

from jsonschema import Draft7Validator


PRODUCT_SCHEMA: Dict[str, Any] = {
    "type": "object",
    "required": ["id", "title", "price", "description", "category", "image"],
    "properties": {
        "id": {"type": "number"},
        "title": {"type": "string"},
        "price": {"type": ["number", "string"]},
        "description": {"type": "string"},
        "category": {"type": "string"},
        "image": {"type": "string"},
        "rating": {
            "type": "object",
            "properties": {
                "rate": {"type": "number"},
                "count": {"type": "number"},
            },
            "required": ["rate", "count"],
            "additionalProperties": True,
        },
    },
    "additionalProperties": True,
}

CART_ITEM_SCHEMA: Dict[str, Any] = {
    "type": "object",
    "required": ["productId", "quantity"],
    "properties": {
        "productId": {"type": "number"},
        "quantity": {"type": "number"},
    },
    "additionalProperties": True,
}

CART_SCHEMA: Dict[str, Any] = {
    "type": "object",
    "required": ["id", "userId", "products"],
    "properties": {
        "id": {"type": "number"},
        "userId": {"type": "number"},
        "date": {"type": "string"},
        "products": {
            "type": "array",
            "items": CART_ITEM_SCHEMA,
        },
    },
    "additionalProperties": True,
}

AUTH_SCHEMA: Dict[str, Any] = {
    "type": "object",
    "required": ["token"],
    "properties": {
        "token": {"type": "string"},
    },
    "additionalProperties": True,
}


def validate_schema(instance: Any, schema: Dict[str, Any]) -> None:
    Draft7Validator(schema).validate(instance)
