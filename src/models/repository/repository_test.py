from src.models.connection.connection_handler import DbConnectionHandler
from .orders_repository import OrdersRepository

db_connection_handler = DbConnectionHandler()
db_connection_handler.connect_to_db()
conn = db_connection_handler.get_db_connection()


def test_insert_order():
    orders_repo = OrdersRepository(conn)
    test_order = {
        "order_id": "12345",
        "product": "Test Product",
        "quantity": 2,
        "price": 19.99,
    }

    # Act
    orders_repo.insert_order(test_order)


def test_insert_orders_bulk():
    orders_repo = OrdersRepository(conn)
    test_orders = [
        {
            "order_id": "12346",
            "product": "Bulk Product 1",
            "quantity": 1,
            "price": 9.99,
        },
        {
            "order_id": "12347",
            "product": "Bulk Product 2",
            "quantity": 3,
            "price": 29.99,
        },
    ]

    # Act
    orders_repo.insert_orders_bulk(test_orders)
