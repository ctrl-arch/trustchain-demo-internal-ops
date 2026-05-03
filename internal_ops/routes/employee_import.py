from flask import Blueprint, jsonify, request
from internal_ops.services.bulk_employee_import import parse_employee_import

import_blueprint = Blueprint("imports", __name__)


@import_blueprint.route("/internal/imports/employees", methods=["POST"])
def import_employees():
    parsed = parse_employee_import(request.data.decode("utf-8"))
    return jsonify({"records": parsed, "count": len(parsed) if isinstance(parsed, list) else 1})
