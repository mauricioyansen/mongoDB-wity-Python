from src.models.repository.interfaces.orders_repository import IOrdersRepository
from src.main.http_types.http_request import HttpRequest
from src.main.http_types.http_response import HttpResponse
from src.errors.error_handler import error_handler
from src.validators.updater_order_validator import updater_order_validator


class RegistryUpdater:
    def __init__(self, orders_repository: IOrdersRepository) -> None:
        self.__orders_repository = orders_repository

    def update(self, req: HttpRequest) -> HttpResponse:
        try:
            order_id = req.params["order_id"]
            body = req.body
            self.__validate_body(body)
            self.__update_order(order_id, body)
            return self.__format_response(order_id)
        except Exception as e:
            return error_handler(e)

    def __validate_body(self, body: dict) -> None:
        updater_order_validator(body)

    def __update_order(self, order_id: str, body: dict) -> None:
        new_data = body["data"]
        self.__orders_repository.edit_order(order_id, new_data)

    def __format_response(self, order_id: dict) -> HttpResponse:
        return HttpResponse(
            status_code=200,
            body={"data": {"order_id": order_id, "type": "Order", "count": 1}},
        )
