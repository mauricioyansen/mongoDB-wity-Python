from src.models.connection.connection_handler import DbConnectionHandler


class OrdersRepository:
    def __init__(self, db_connection: DbConnectionHandler) -> None:
        self.__db_connection = db_connection
        self.__collection = "orders"

    def insert_order(self, order_data: dict) -> None:
        collection = self.__db_connection.get_collection(self.__collection)
        collection.insert_one(order_data)

    def insert_orders_bulk(self, orders_data: list) -> None:
        collection = self.__db_connection.get_collection(self.__collection)
        collection.insert_many(orders_data)
