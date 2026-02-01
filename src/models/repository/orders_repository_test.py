from .orders_repository import OrdersRepository


class CollectionMock:
    def __init__(self) -> None:
        self.insert_one_attributes = {}
        self.find_attributes = {}
        self.update_one_attributes = {}
        self.delete_one_attributes = {}
        self.insert_many_attributes = {}

    def insert_one(self, input_data: any):
        self.insert_one_attributes["dict"] = input_data

    def find(self, *args):
        self.find_attributes["args"] = args
        return []


class DbCollectionMock:
    def __init__(self, collection) -> None:
        self.get_collection_attributes = {}
        self.collection = collection

    def get_collection(self, collection_name: str) -> CollectionMock:
        self.get_collection_attributes["name"] = collection_name
        return self.collection


def test_insert_order():
    collection_mock = CollectionMock()
    db_connection_mock = DbCollectionMock(collection_mock)
    orders_repository = OrdersRepository(db_connection_mock)

    order_data = {"order_id": "123", "item": "book", "quantity": 2}
    orders_repository.insert_order(order_data)

    assert collection_mock.insert_one_attributes["dict"] == order_data


def test_select_many_with_properties():
    collection_mock = CollectionMock()
    db_connection_mock = DbCollectionMock(collection_mock)
    orders_repository = OrdersRepository(db_connection_mock)

    order_filter = {"order_id": "123"}
    properties = {"item": 1, "quantity": 1}

    orders_repository.select_many_with_properties(order_filter, properties)

    assert collection_mock.find_attributes["args"] == (order_filter, properties)
    assert db_connection_mock.get_collection_attributes["name"] == "orders"
