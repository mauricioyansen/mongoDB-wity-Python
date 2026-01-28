import os
from dotenv import load_dotenv

load_dotenv()

# Variáveis de ambiente
MONGO_URL = os.getenv("MONGO_URL", "mongodb://localhost:27017")
DATABASE_NAME = os.getenv("DATABASE_NAME", "dev_db")
DEBUG = os.getenv("DEBUG", "False").lower() == "true"
