"""
config.py

Application configuration for the Task Manager API.

Centralises all settings so the rest of the project stays clean and
easy to configure (e.g. swapping the database later).
"""

import os

# Absolute path to the directory that contains this file (task_manager/).
# Using an absolute path means the SQLite file is always created next to
# the application code, no matter where the app is launched from.
BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config:
    """Default configuration values used by the Flask application."""

    # Used by Flask for signing session cookies / flash data etc.
    # Override with a strong random value in production.
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-change-me")

    # SQLite database file (created automatically on first run).
    # sqlite:/// with an absolute path guarantees the file lands at
    # <project>/tasks.db
    SQLALCHEMY_DATABASE_URI = "sqlite:///" + os.path.join(BASE_DIR, "tasks.db")

    # Disable the SQLAlchemy modification tracker (uses extra memory and
    # is not needed for this project).
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Keep JSON fields in the same order as defined in Task.to_dict().
    JSON_SORT_KEYS = False

