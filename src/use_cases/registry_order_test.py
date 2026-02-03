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
        body={"data": {"product_id": 1, "quantity": 2, "price": 100.0}}
    )

    # Act
    response = registry_order_use_case.registry(http_request)

    # Assert
    assert response.status_code == 201
    assert response.body == {"message": "Order registered successfully."}
    assert len(orders_repository_mock.inserted_orders) == 1
    inserted_order = orders_repository_mock.inserted_orders[0]
    assert inserted_order["product_id"] == 1
    assert inserted_order["quantity"] == 2
    assert inserted_order["price"] == 100.0
    assert "created_at" in inserted_order


def test_registry_order_failure():
    # Arrange
    orders_repository_mock = FailingOrdersRepositoryMock()
    registry_order_use_case = RegistryOrder(orders_repository_mock)

    http_request = HttpRequest(
        body={"data": {"product_id": 1, "quantity": 2, "price": 100.0}}
    )

    # Act
    response = registry_order_use_case.registry(http_request)

    # Assert
    assert response.status_code == 400
    assert response.body == {"error": "Database error"}
