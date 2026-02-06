from src.main.http_types.http_request import HttpRequest
from .registry_order import RegistryOrder


class OrdersRepositoryMock:
    def __init__(self):
        self.inserted_orders = []

    def insert_order(self, order: dict) -> None:
        self.inserted_orders.append(order)


class FailingOrdersRepositoryMock:
    def insert_order(self, order: dict) -> None:
        raise Exception("Database error")


def test_registry_order_success():
    # Arrange
    orders_repository_mock = OrdersRepositoryMock()
    registry_order_use_case = RegistryOrder(orders_repository_mock)

    http_request = HttpRequest(
        body={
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
    )

    # Act
    response = registry_order_use_case.registry(http_request)

    # Assert
    assert response.status_code == 201
    assert response.body == {"message": "Order registered successfully."}
    assert len(orders_repository_mock.inserted_orders) == 1
    inserted_order = orders_repository_mock.inserted_orders[0]
    assert inserted_order["name"] == "Kartana"
    assert inserted_order["address"] == "Limeira"
    assert inserted_order["cupom"] is False
    assert "created_at" in inserted_order


def test_registry_order_failure():
    # Arrange
    orders_repository_mock = FailingOrdersRepositoryMock()
    registry_order_use_case = RegistryOrder(orders_repository_mock)

    http_request = HttpRequest(
        body={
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
    )

    # Act
    response = registry_order_use_case.registry(http_request)

    # Assert
    assert response.status_code == 500
    assert response.body == {
        "errors": [{"detail": "Database error", "title": "Internal Server Error"}]
    }
