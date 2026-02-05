import pytest
from .registry_order_validator import registry_order_validator


def test_registry_order_validator_success():
    body = {
        "data": {
            "name": "Kartana",
            "address": "Limeira",
            "cupom": False,
            "items": [
                {"item": "Coca", "quantity": 5},
                {"item": "Pizza", "quantity": 1},
            ],
        }
    }

    registry_order_validator(body)


def test_registry_order_validator_error():
    body_with_error = {
        "data": {
            "name": "Kartana",
            "address": "Limeira",
            "cupom": "not a boolean",
            "items": [
                {"item": "Coca", "quantity": 5},
                {"item": "Pizza", "quantity": 1},
            ],
        }
    }

    with pytest.raises(Exception):
        registry_order_validator(body_with_error)
