from pymongo import MongoClient
from src.configs.env import MONGO_URL, DATABASE_NAME


class DbConnectionHandler:
    def __init__(self, db_name: str = DATABASE_NAME):
        self.__client = None
        self.__db_name = db_name
        self.__db = None

    def connect_to_db(self):
        self.__client = MongoClient(MONGO_URL)
        self.__db = self.__client[self.__db_name]
        return self.__db

    def get_db_connection(self):
        return self.__db


db = DbConnectionHandler()
