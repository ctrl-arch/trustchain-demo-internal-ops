from flask import Flask
from internal_ops.routes.tickets import tickets_blueprint
from internal_ops.routes.employee_import import import_blueprint


def create_app():
    app = Flask(__name__)
    app.config["SERVICE_NAME"] = "trustchain-demo-internal-ops"
    app.register_blueprint(tickets_blueprint)
    app.register_blueprint(import_blueprint)
    return app
