"""
app.py

Entry point for the Flask Task Manager API.

Creates and configures the Flask application, registers the routes
blueprint, automatically creates the SQLite tables when the database
file does not exist yet, and starts the development server.
"""

import os

from flask import Flask, jsonify

from config import Config
from models import db
from routes import tasks_bp


def create_app(config_class=Config):
    """
    Application factory — creates and returns a fully configured app.

    Splitting app creation into a function makes the app easy to test
    and easy to serve with a WSGI server such as Gunicorn.
    """
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Create Flask's instance folder (convention for instance-specific data).
    os.makedirs(app.instance_path, exist_ok=True)

    # Bind the SQLAlchemy extension to this application.
    db.init_app(app)

    # Register the Blueprint that contains all /tasks routes.
    app.register_blueprint(tasks_bp)

    # ------------------------------------------------------------------
    # Global JSON error handlers — guarantee the API always returns JSON,
    # even for unexpected or framework-generated errors.
    # ------------------------------------------------------------------
    @app.errorhandler(400)
    def bad_request(_error):
        """Return JSON for HTTP 400 Bad Request."""
        return jsonify({"error": "Bad request"}), 400

    @app.errorhandler(404)
    def not_found(_error):
        """Return JSON for HTTP 404 Not Found."""
        return jsonify({"error": "Resource not found"}), 404

    @app.errorhandler(405)
    def method_not_allowed(_error):
        """Return JSON for HTTP 405 Method Not Allowed."""
        return jsonify({"error": "Method not allowed"}), 405

    @app.errorhandler(500)
    def internal_server_error(_error):
        """Return JSON for HTTP 500 Internal Server Error."""
        db.session.rollback()  # Undo any uncommitted half-written changes.
        return jsonify({"error": "Internal server error"}), 500

    # ------------------------------------------------------------------
    # Create the database tables automatically if they do not exist yet.
    # db.create_all() only creates missing tables — existing data in
    # tasks.db is never touched.
    # ------------------------------------------------------------------
    with app.app_context():
        db.create_all()

    return app


# Module-level app instance — importable by WSGI servers and test clients.
app = create_app()


if __name__ == "__main__":
    # Run the development server. Use debug=False in production.
    app.run(debug=True, host="0.0.0.0", port=5000)

