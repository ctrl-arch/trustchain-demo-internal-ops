from flask import Blueprint, jsonify, request
from internal_ops.auth.sso_context import current_internal_user
from internal_ops.services.hr_gateway import fetch_employee_profile
from internal_ops.services.ticket_service import create_ticket

tickets_blueprint = Blueprint("tickets", __name__)


@tickets_blueprint.route("/internal/tickets", methods=["POST"])
def create_internal_ticket():
    user = current_internal_user(request.headers)
    employee = fetch_employee_profile(request.json.get("employeeId", user["subject"]))
    ticket = create_ticket(request.json, employee, user)
    return jsonify(ticket)
