from flask import Blueprint, jsonify, request
from src.main.composer.registry_finder_composer import registry_finder_composer
from src.main.composer.registry_updater_composer import registry_updater_composer
from src.main.http_types.http_request import HttpRequest
from src.main.composer.registry_order_composer import registry_order_composer

delivery_routes_bp = Blueprint("delivery_routes", __name__)


@delivery_routes_bp.route("/delivery/order", methods=["POST"])
def registry_order():
    use_case = registry_order_composer()
    req = HttpRequest(body=request.json)
    res = use_case.registry(req)
    return jsonify(res.body), res.status_code


@delivery_routes_bp.route("/delivery/order/<order_id>", methods=["GET"])
def registry_finder(order_id):
    use_case = registry_finder_composer()
    req = HttpRequest(params={"order_id": order_id})
    res = use_case.find(req)
    return jsonify(res.body), res.status_code


@delivery_routes_bp.route("/delivery/order/<order_id>", methods=["PATCH"])
def registry_updater(order_id):
    use_case = registry_updater_composer()
    req = HttpRequest(params={"order_id": order_id}, body=request.json)
    res = use_case.update(req)
    return jsonify(res.body), res.status_code
