"""
models.py

Defines the SQLAlchemy ORM model used by the Task Manager API.

Important: All data is persisted permanently inside the SQLite database
(tasks.db). No lists, dictionaries or other in-memory structures are
used for storage.
"""

from datetime import datetime, timezone

from flask_sqlalchemy import SQLAlchemy

# ---------------------------------------------------------------------------
# SQLAlchemy instance
# ---------------------------------------------------------------------------
# The extension is created without an app and bound to the Flask app later
# via db.init_app(app) inside app.py. This avoids circular imports.
db = SQLAlchemy()


# ---------------------------------------------------------------------------
# Status constants
# ---------------------------------------------------------------------------
class TaskStatus:
    """Allowed values for a Task's ``status`` column."""

    PENDING = "pending"      # Default status when a task is created
    COMPLETED = "completed"  # Status after the task has been finished

    @classmethod
    def allowed_values(cls):
        """Return the set of every valid status value."""
        return {cls.PENDING, cls.COMPLETED}


def utc_now():
    """
    Return the current UTC time as a timezone-naive datetime.

    The SQLAlchemy ``DateTime`` column type and SQLite store timestamps
    without timezone information, so we convert the tz-aware value into a
    naive one while still representing UTC.
    """
    return datetime.now(timezone.utc).replace(tzinfo=None)


# ---------------------------------------------------------------------------
# Task ORM model
# ---------------------------------------------------------------------------
class Task(db.Model):
    """Task model mapped to the ``tasks`` table in the SQLite database."""

    __tablename__ = "tasks"

    # Primary key — auto-incremented by SQLite for every new row.
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)

    # Title — required and cannot be empty (enforced in routes.py too).
    title = db.Column(db.String(200), nullable=False)

    # Description — optional; Text() allows arbitrary length.
    description = db.Column(db.Text, nullable=True)

    # Status — either "pending" or "completed" (defaults to "pending").
    status = db.Column(db.String(20), nullable=False, default=TaskStatus.PENDING)

    # Timestamp auto-generated once with the current UTC time on insert.
    created_at = db.Column(db.DateTime, nullable=False, default=utc_now)

    def __init__(self, title, description=None, status=TaskStatus.PENDING):
        """Create a new Task instance with sensible defaults."""
        self.title = title
        self.description = description
        self.status = status

    def to_dict(self):
        """Convert this model instance into a JSON-serialisable dictionary."""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "status": self.status,
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }

