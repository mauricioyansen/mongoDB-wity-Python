from flask import Blueprint, jsonify, request
from src.main.http_types.http_request import HttpRequest
from src.main.composer.registry_order_composer import registry_order_composer

delivery_routes_bp = Blueprint("delivery_routes", __name__)


@delivery_routes_bp.route("/delivery/order", methods=["POST"])
def registry_order():
    use_case = registry_order_composer()
    req = HttpRequest(body=request.json)
    res = use_case.registry(req)
    return jsonify(res.body), res.status_code
