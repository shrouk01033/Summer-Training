# ✅ Task Manager RESTful API

A complete, production-ready **RESTful Task Manager API** built with
**Python 3**, **Flask** and **Flask-SQLAlchemy**, using a permanent
**SQLite** database for storage.

> **No in-memory storage.** All tasks are persisted permanently in a
> `tasks.db` file using the SQLAlchemy ORM.

---

## ✨ Features

- Full **CRUD** operations: `POST`, `GET`, `PUT`, `PATCH`, `DELETE`
- **SQLite** database (`tasks.db`) — created automatically on first run
- **SQLAlchemy ORM** — models and routes separated into different files
- JSON-only responses with proper HTTP status codes
- Input validation with clear error messages (HTTP 400)
- Comprehensive error handling (400, 404, 405, 500)
- Application configuration isolated in `config.py`

---

## 📂 Project Structure

```
task_manager/
│── app.py            # App factory, config, blueprint registration, table creation
│── models.py          # Task ORM model + database instance
│── routes.py          # All CRUD endpoints (Flask Blueprint)
│── config.py          # Application configuration
│── requirements.txt   # Python dependencies
│── README.md          # This file
│── tasks.db           # SQLite database (auto-generated)
└── instance/          # Flask instance folder (auto-generated)
```

---

## 🚀 Installation

### 1. Prerequisites

- **Python 3.6+** installed on your machine.
- Check your version:

```bash
python --version
```

### 2. Clone / navigate to the project

```bash
cd Task-3/task_manager
```

### 3. Create a virtual environment

**Windows (Command Prompt / PowerShell):**

```bash
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` at the start of your terminal prompt.

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

This installs `Flask` and `Flask-SQLAlchemy` (and their dependencies).

---

## ▶️ Running the application

With the virtual environment still active:

```bash
python app.py
```

You should see output similar to:

```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
```

The `tasks.db` database file and `instance/` folder are created
automatically on first run. The API is now available at:

```
http://127.0.0.1:5000
```

To stop the server press `Ctrl + C`.

---

## 🔌 API Endpoints

| Method | Endpoint        | Description                          | Success Code |
|--------|-----------------|--------------------------------------|--------------|
| POST   | `/tasks`        | Create a new task                    | 201          |
| GET    | `/tasks`        | Get all tasks                        | 200          |
| GET    | `/tasks/<id>`   | Get a single task by id              | 200          |
| PUT    | `/tasks/<id>`   | Replace an existing task (full)      | 200          |
| PATCH  | `/tasks/<id>`   | Update only the provided fields      | 200          |
| DELETE | `/tasks/<id>`   | Delete a task                        | 204          |

### Task object shape

```json
{
  "id": 1,
  "title": "Finish API assignment",
  "description": "Complete CRUD operations",
  "status": "pending",
  "created_at": "2025-01-01T10:00:00"
}
```

`status` only accepts `"pending"` or `"completed"` (default: `"pending"`).

---

## 🧪 Testing with Postman

### Setup

1. Open **Postman**.
2. Make sure the server is running (`python app.py`).
3. Create a new request for each example below.
4. Set the **method** and **URL** as shown.
5. For requests with a body, select `Body` → `raw` → `JSON`.

---

### 1. POST /tasks — Create a task

- **Method:** `POST`
- **URL:** `http://127.0.0.1:5000/tasks`
- **Headers:** `Content-Type: application/json`
- **Body (raw JSON):**

```json
{
  "title": "Finish API assignment",
  "description": "Complete CRUD operations"
}
```

- **Expected Response — `201 Created`:**

```json
{
  "id": 1,
  "title": "Finish API assignment",
  "description": "Complete CRUD operations",
  "status": "pending",
  "created_at": "2025-01-01T10:00:00"
}
```

> **Validation example** — empty title returns `400`:
>
> ```json
> {
>   "error": "Title cannot be empty"
> }
> ```

---

### 2. GET /tasks — Get all tasks

- **Method:** `GET`
- **URL:** `http://127.0.0.1:5000/tasks`

- **Expected Response — `200 OK`:**

```json
[
  {
    "id": 1,
    "title": "Finish API assignment",
    "description": "Complete CRUD operations",
    "status": "pending",
    "created_at": "2025-01-01T10:00:00"
  }
]
```

Returns an empty array `[]` when no tasks exist yet.

---

### 3. GET /tasks/:id — Get a single task

- **Method:** `GET`
- **URL:** `http://127.0.0.1:5000/tasks/1`

- **Expected Response — `200 OK`:**

```json
{
  "id": 1,
  "title": "Finish API assignment",
  "description": "Complete CRUD operations",
  "status": "pending",
  "created_at": "2025-01-01T10:00:00"
}
```

- **Not found — `404`:**

```json
{
  "error": "Task not found"
}
```

---

### 4. PUT /tasks/:id — Replace a task (full update)

Replaces **all** fields of the task. A title is required.

- **Method:** `PUT`
- **URL:** `http://127.0.0.1:5000/tasks/1`
- **Headers:** `Content-Type: application/json`
- **Body (raw JSON):**

```json
{
  "title": "Updated title",
  "description": "Completely new description",
  "status": "completed"
}
```

- **Expected Response — `200 OK`:**

```json
{
  "id": 1,
  "title": "Updated title",
  "description": "Completely new description",
  "status": "completed",
  "created_at": "2025-01-01T10:00:00"
}
```

---

### 5. PATCH /tasks/:id — Partial update

Updates **only** the fields you include.

- **Method:** `PATCH`
- **URL:** `http://127.0.0.1:5000/tasks/1`
- **Headers:** `Content-Type: application/json`
- **Body (raw JSON):**

```json
{
  "status": "completed"
}
```

- **Expected Response — `200 OK`:**

```json
{
  "id": 1,
  "title": "Updated title",
  "description": "Completely new description",
  "status": "completed",
  "created_at": "2025-01-01T10:00:00"
}
```

> **Validation example** — invalid status returns `400`:
>
> ```json
> {
>   "error": "Status must be either 'pending' or 'completed'"
> }
> ```

---

### 6. DELETE /tasks/:id — Delete a task

- **Method:** `DELETE`
- **URL:** `http://127.0.0.1:5000/tasks/1`

- **Expected Response — `204 No Content`** (empty body).

---

## 🛠️ Error Handling

All errors are returned as JSON with the appropriate HTTP status code:

| Status | Example Body |
|--------|--------------|
| `400`  | `{"error": "Title cannot be empty"}` |
| `404`  | `{"error": "Task not found"}` |
| `405`  | `{"error": "Method not allowed"}` |
| `500`  | `{"error": "Internal server error"}` |

---

## 📄 License

This project is for educational purposes (summer training).
