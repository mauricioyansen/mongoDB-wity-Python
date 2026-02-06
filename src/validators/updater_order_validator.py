from cerberus import Validator
from src.errors.types.http_unprocessable_entity import HttpUnprocessableEntityError


def updater_order_validator(body: any):
    body_validator = Validator(
        {
            "data": {
                "type": "dict",
                "schema": {
                    "name": {"type": "string"},
                    "address": {"type": "string"},
                    "cupom": {"type": "boolean"},
                },
            }
        }
    )

    res = body_validator.validate(body)
    if res is False:
        raise HttpUnprocessableEntityError(body_validator.errors)
