from datetime import datetime
from src.models.repository.interfaces.orders_repository import IOrdersRepository
from src.main.http_types.http_request import HttpRequest
from src.main.http_types.http_response import HttpResponse
from src.validators.registry_order_validator import registry_order_validator
from src.errors.error_handler import error_handler


class RegistryOrder:
    def __init__(self, orders_repository: IOrdersRepository) -> None:
        self.__orders_repository = orders_repository

    def registry(self, req: HttpRequest) -> HttpResponse:
        try:
            body = req.body
            self.__validate_body(body)
            new_order = self.__format_new_order(body)
            self.__registry_order(new_order)
            return self.__format_response()
        except Exception as e:
            return error_handler(e)

    def __validate_body(self, body: dict) -> None:
        registry_order_validator(body)

    def __format_new_order(self, order_data: dict) -> dict:
        new_order = order_data["data"]
        new_order = {**new_order, "created_at": datetime.now()}
        return new_order

    def __registry_order(self, new_order: dict) -> None:
        self.__orders_repository.insert_order(new_order)

    def __format_response(self) -> HttpResponse:
        return HttpResponse(
            status_code=201, body={"message": "Order registered successfully."}
        )
