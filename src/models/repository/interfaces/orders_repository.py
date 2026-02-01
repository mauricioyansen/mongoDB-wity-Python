from abc import ABC, abstractmethod


class IOrdersRepository(ABC):
    @abstractmethod
    def insert_order(self, order_data: dict) -> None:
        pass

    @abstractmethod
    def insert_orders_bulk(self, orders_data: list) -> None:
        pass

    @abstractmethod
    def find_all_orders(self, order_filter: dict) -> list:
        pass

    @abstractmethod
    def find_order_by_id(self, order_id: str) -> dict:
        pass

    @abstractmethod
    def find_first_order(self, order_filter: dict) -> dict:
        pass

    @abstractmethod
    def select_many_with_properties(self, order_filter: dict, properties: dict) -> list:
        pass

    @abstractmethod
    def select_if_property_exists(self, property_name: str) -> list:
        pass

    @abstractmethod
    def edit_order(self, order_id: str, update_data: dict) -> None:
        pass

    @abstractmethod
    def edit_orders_bulk(self, order_filter: dict, update_data: dict) -> None:
        pass

    @abstractmethod
    def delete_order(self, order_id: str) -> None:
        pass

    @abstractmethod
    def delete_orders_bulk(self, order_filter: dict) -> None:
        pass
