"""
routes.py

All HTTP endpoints for the Task Manager API live here, organised in a
Flask Blueprint so they can be registered on the app in app.py.

Every endpoint reads from / writes to the SQLite database through the
SQLAlchemy ORM — nothing is kept in memory.
"""

from flask import Blueprint, jsonify, request

from models import Task, TaskStatus, db

# ---------------------------------------------------------------------------
# Blueprint
# ---------------------------------------------------------------------------
# A Blueprint allows the routes to live in a separate file while still
# being registered on the main Flask application.
tasks_bp = Blueprint("tasks", __name__)


# ---------------------------------------------------------------------------
# Validation helpers
# ---------------------------------------------------------------------------
def validate_title(title):
    """
    Validate a task title.

    Returns an error message string if the title is invalid,
    otherwise returns ``None``.
    """
    if title is None:
        return "Title is required"
    if not isinstance(title, str):
        return "Title must be a string"
    if not title.strip():
        return "Title cannot be empty"
    return None


def validate_status(status):
    """
    Validate a task status.

    The only allowed values are ``pending`` and ``completed``.
    Returns an error message string if invalid, otherwise ``None``.
    """
    if status is not None and status not in TaskStatus.allowed_values():
        return "Status must be either 'pending' or 'completed'"
    return None


def find_task_or_404(task_id):
    """
    Fetch a task by id from the database.

    Returns ``(task, None, None)`` if found, otherwise
    ``(None, json_response, 404)``.
    """
    task = db.session.get(Task, task_id)
    if task is None:
        return None, jsonify({"error": "Task not found"}), 404
    return task, None, None


# ---------------------------------------------------------------------------
# POST /tasks — Create a new task
# ---------------------------------------------------------------------------
@tasks_bp.route("/tasks", methods=["POST"])
def create_task():
    """Create a new task. Returns HTTP 201 Created on success."""
    data = request.get_json(silent=True)

    # The request body must be valid JSON containing an object.
    if not isinstance(data, dict):
        return jsonify({"error": "Request body must be valid JSON"}), 400

    # Title is required and cannot be empty / whitespace-only.
    title_error = validate_title(data.get("title"))
    if title_error:
        return jsonify({"error": title_error}), 400

    # Status is optional but must be a valid value when provided.
    status = data.get("status")
    status_error = validate_status(status)
    if status_error:
        return jsonify({"error": status_error}), 400

    # Build and persist the new task in the SQLite database.
    task = Task(
        title=data["title"].strip(),
        description=data.get("description"),
        status=status or TaskStatus.PENDING,
    )
    db.session.add(task)
    db.session.commit()

    return jsonify(task.to_dict()), 201


# ---------------------------------------------------------------------------
# GET /tasks — Return all tasks
# ---------------------------------------------------------------------------
@tasks_bp.route("/tasks", methods=["GET"])
def get_all_tasks():
    """Return every task in the database, ordered by ascending id."""
    tasks = Task.query.order_by(Task.id.asc()).all()
    return jsonify([task.to_dict() for task in tasks]), 200


# ---------------------------------------------------------------------------
# GET /tasks/<id> — Return a single task
# ---------------------------------------------------------------------------
@tasks_bp.route("/tasks/<int:task_id>", methods=["GET"])
def get_single_task(task_id):
    """Return one task by id, or HTTP 404 if it does not exist."""
    task, error_response, status = find_task_or_404(task_id)
    if task is None:
        return error_response, status

    return jsonify(task.to_dict()), 200


# ---------------------------------------------------------------------------
# PUT /tasks/<id> — Replace an existing task
# ---------------------------------------------------------------------------
@tasks_bp.route("/tasks/<int:task_id>", methods=["PUT"])
def replace_task(task_id):
    """Fully replace an existing task with the provided JSON body."""
    task, error_response, status = find_task_or_404(task_id)
    if task is None:
        return error_response, status

    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Request body must be valid JSON"}), 400

    # PUT performs a full replacement, so a valid title is mandatory.
    title_error = validate_title(data.get("title"))
    if title_error:
        return jsonify({"error": title_error}), 400

    # Status is optional but must be valid when provided.
    status_value = data.get("status")
    status_error = validate_status(status_value)
    if status_error:
        return jsonify({"error": status_error}), 400

    # Overwrite every field on the existing task.
    task.title = data["title"].strip()
    task.description = data.get("description")
    task.status = status_value or TaskStatus.PENDING
    db.session.commit()

    return jsonify(task.to_dict()), 200


# ---------------------------------------------------------------------------
# PATCH /tasks/<id> — Update only the provided fields
# ---------------------------------------------------------------------------
@tasks_bp.route("/tasks/<int:task_id>", methods=["PATCH"])
def update_task(task_id):
    """Update only the fields that were actually provided in the body."""
    task, error_response, status = find_task_or_404(task_id)
    if task is None:
        return error_response, status

    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Request body must be valid JSON"}), 400

    # Title — updated only when it is present in the payload.
    if "title" in data:
        title_error = validate_title(data.get("title"))
        if title_error:
            return jsonify({"error": title_error}), 400
        task.title = data["title"].strip()

    # Status — updated only when it is present in the payload.
    if "status" in data:
        status_error = validate_status(data.get("status"))
        if status_error:
            return jsonify({"error": status_error}), 400
        task.status = data["status"]

    # Description — updated only when it is present in the payload.
    if "description" in data:
        task.description = data.get("description")

    db.session.commit()
    return jsonify(task.to_dict()), 200


# ---------------------------------------------------------------------------
# DELETE /tasks/<id> — Delete a task
# ---------------------------------------------------------------------------
@tasks_bp.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    """Delete an existing task. Returns HTTP 204 No Content on success."""
    task, error_response, status = find_task_or_404(task_id)
    if task is None:
        return error_response, status

    db.session.delete(task)
    db.session.commit()

    # 204 No Content must not contain a response body.
    return "", 204

