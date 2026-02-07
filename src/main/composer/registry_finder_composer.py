from src.use_cases.registry_finder import RegistryFinder
from src.models.repository.orders_repository import OrdersRepository
from src.models.connection.connection_handler import db


def registry_finder_composer():
    conn = db.get_db_connection()
    model = OrdersRepository(conn)
    use_case = RegistryFinder(model)

    return use_case
