from bson import ObjectId
from src.models.connection.connection_handler import DbConnectionHandler
from .interfaces.orders_repository import IOrdersRepository


class OrdersRepository(IOrdersRepository):
    def __init__(self, db_connection: DbConnectionHandler) -> None:
        self.__db_connection = db_connection
        self.__collection = "orders"

    def insert_order(self, order_data: dict) -> None:
        collection = self.__db_connection.get_collection(self.__collection)
        collection.insert_one(order_data)

    def insert_orders_bulk(self, orders_data: list) -> None:
        collection = self.__db_connection.get_collection(self.__collection)
        collection.insert_many(orders_data)

    def find_all_orders(self, order_filter: dict) -> list:
        collection = self.__db_connection.get_collection(self.__collection)
        data = collection.find(order_filter)
        return list(data)

    def find_order_by_id(self, order_id: str) -> dict:
        collection = self.__db_connection.get_collection(self.__collection)
        data = collection.find_one({"_id": ObjectId(order_id)})
        return data

    def find_first_order(self, order_filter: dict) -> dict:
        collection = self.__db_connection.get_collection(self.__collection)
        data = collection.find_one(order_filter)
        return data

    def select_many_with_properties(self, order_filter: dict, properties: dict) -> list:
        collection = self.__db_connection.get_collection(self.__collection)
        data = collection.find(order_filter, properties)
        return list(data)

    def select_if_property_exists(self, property_name: str) -> list:
        collection = self.__db_connection.get_collection(self.__collection)
        data = collection.find({property_name: {"$exists": True}})
        return list(data)

    def edit_order(self, order_id: str, update_data: dict) -> None:
        collection = self.__db_connection.get_collection(self.__collection)
        collection.update_one({"_id": ObjectId(order_id)}, {"$set": update_data})

    def edit_orders_bulk(self, order_filter: dict, update_data: dict) -> None:
        collection = self.__db_connection.get_collection(self.__collection)
        collection.update_many(order_filter, {"$set": update_data})

    def delete_order(self, order_id: str) -> None:
        collection = self.__db_connection.get_collection(self.__collection)
        collection.delete_one({"order_id": order_id})

    def delete_orders_bulk(self, order_filter: dict) -> None:
        collection = self.__db_connection.get_collection(self.__collection)
        collection.delete_many(order_filter)
