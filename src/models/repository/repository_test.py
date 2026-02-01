# import pytest
# from src.models.connection.connection_handler import DbConnectionHandler
# from .orders_repository import OrdersRepository

# db_connection_handler = DbConnectionHandler()
# db_connection_handler.connect_to_db()
# conn = db_connection_handler.get_db_connection()


# @pytest.mark.skip(reason="Skipping database tests")
# def test_insert_order():
#     orders_repo = OrdersRepository(conn)
#     test_order = {
#         "order_id": "12345",
#         "product": "Test Product",
#         "quantity": 2,
#         "price": 19.99,
#     }

#     # Act
#     orders_repo.insert_order(test_order)


# @pytest.mark.skip(reason="Skipping database tests")
# def test_insert_orders_bulk():
#     orders_repo = OrdersRepository(conn)
#     test_orders = [
#         {
#             "order_id": "12346",
#             "product": "Bulk Product 1",
#             "quantity": 1,
#             "price": 9.99,
#         },
#         {
#             "order_id": "12347",
#             "product": "Bulk Product 2",
#             "quantity": 3,
#             "price": 29.99,
#         },
#     ]

#     # Act
#     orders_repo.insert_orders_bulk(test_orders)


# @pytest.mark.skip(reason="Skipping database tests")
# def test_find_all_orders():
#     orders_repo = OrdersRepository(conn)
#     order_filter = {"product": "Test Product"}

#     res = orders_repo.find_all_orders(order_filter)
#     print()
#     print(res)


# @pytest.mark.skip(reason="Skipping database tests")
# def test_find_order_by_id():
#     orders_repo = OrdersRepository(conn)
#     order_id = "12345"

#     res = orders_repo.find_order_by_id(order_id)
#     print()
#     print(res)


# @pytest.mark.skip(reason="Skipping database tests")
# def test_find_first_order():
#     orders_repo = OrdersRepository(conn)
#     order_filter = {"product": "Test Product"}

#     res = orders_repo.find_first_order(order_filter)
#     print()
#     print(res)


# @pytest.mark.skip(reason="Skipping database tests")
# def test_select_many_with_properties():
#     orders_repo = OrdersRepository(conn)
#     order_filter = {"product": "Test Product"}
#     properties = {"order_id": 1, "price": 1, "_id": 0}

#     res = orders_repo.select_many_with_properties(order_filter, properties)
#     print()
#     print(res)


# @pytest.mark.skip(reason="Skipping database tests")
# def test_select_if_property_exists():
#     orders_repo = OrdersRepository(conn)
#     property_name = "address"

#     res = orders_repo.select_if_property_exists(property_name)
#     print()
#     print(res)


# @pytest.mark.skip(reason="Skipping database tests")
# def test_edit_order():
#     orders_repo = OrdersRepository(conn)
#     order_id = "12345"
#     update_data = {"quantity": 5, "price": 17.99}

#     # Act
#     orders_repo.edit_order(order_id, update_data)


# @pytest.mark.skip(reason="Skipping database tests")
# def test_edit_orders_bulk():
#     orders_repo = OrdersRepository(conn)
#     order_filter = {"product": "Bulk Product 1"}
#     update_data = {"price": 8.99}

#     # Act
#     orders_repo.edit_orders_bulk(order_filter, update_data)


# @pytest.mark.skip(reason="Skipping database tests")
# def test_delete_order():
#     orders_repo = OrdersRepository(conn)
#     order_id = "12347"

#     # Act
#     orders_repo.delete_order(order_id)


# @pytest.mark.skip(reason="Skipping database tests")
# def test_delete_orders_bulk():
#     orders_repo = OrdersRepository(conn)
#     order_filter = {"quantity": {"$gte": 1}}

#     # Act
#     orders_repo.delete_orders_bulk(order_filter)
