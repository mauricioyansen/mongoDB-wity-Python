from flask import Flask
from src.main.server.routes.delivery_routes import delivery_routes_bp

app = Flask(__name__)
app.register_blueprint(delivery_routes_bp)


@app.route("/health", methods=["GET"])
def health_check():
    return {"status": "healthy"}
