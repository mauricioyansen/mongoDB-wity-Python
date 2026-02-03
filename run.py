from src.main.server.server import app
from src.models.connection.connection_handler import db

if __name__ == "__main__":
    db.connect_to_db()
    app.run(host="0.0.0.0", port=3000)
