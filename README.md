# 📝 Todo-Challenge

A professional Django REST API for managing your ToDo list, featuring JWT authentication, PostgreSQL, Docker deployment, and comprehensive testing.

---

## 🚀 Features

- **User Authentication:** Register and login with JWT.
- **Task Management:** Create, list (with pagination), search, filter by date, mark as completed, and delete tasks.
- **API Documentation:** Interactive OpenAPI docs at `/api/docs/`.
- **Database:** PostgreSQL (SQLite fallback for development).
- **Testing:** Unit and integration tests included.
- **Logging:** Console logs for debugging.
- **Dockerized:** Quick setup with Docker and Docker Compose.

---

## 🛠️ Tech Stack

- **Backend:** Django & Django REST Framework
- **Auth:** JWT (`djangorestframework-simplejwt`)
- **Database:** PostgreSQL
- **Filters/Search:** `django-filters`, DRF Search
- **Docs:** `drf-spectacular` (Swagger UI)
- **Containers:** Docker & Docker Compose
- **Testing:** Pytest & Django test runner

---

## ⚡ Quickstart

### Local Setup

```bash
git clone https://github.com/yourusername/todo-challenge.git
cd todo-challenge

python -m venv .venv
.venv\Scripts\activate  # Windows
# source .venv/bin/activate  # Linux/Mac

pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

App available at: [http://localhost:8000](http://localhost:8000)

### Docker Setup

```bash
docker compose up --build
```

- API: [http://localhost:8000/api](http://localhost:8000/api)
- Docs: [http://localhost:8000/api/docs/](http://localhost:8000/api/docs/)
- Admin: [http://localhost:8000/admin/](http://localhost:8000/admin/)

---

## 🔑 Authentication

### Register

```http
POST /api/auth/register/
{
  "username": "youruser",
  "password": "yourpass"
}
```

### Login

```http
POST /api/auth/token/
{
  "username": "youruser",
  "password": "yourpass"
}
```

Returns:  
```json
{
  "access": "<JWT_TOKEN>",
  "refresh": "<REFRESH_TOKEN>"
}
```

Add header to requests:  
`Authorization: Bearer <JWT_TOKEN>`

---

## 📚 API Endpoints

| Method | Endpoint                | Description                |
|--------|------------------------ |----------------------------|
| POST   | `/api/tasks/`           | Create a new task          |
| GET    | `/api/tasks/`           | List tasks (with filters)  |
| GET    | `/api/tasks/?search=...`| Search tasks by content    |
| GET    | `/api/tasks/?created_date_after=YYYY-MM-DD&created_date_before=YYYY-MM-DD` | Filter by date range |
| POST   | `/api/tasks/<id>/complete/` | Mark as completed     |
| DELETE | `/api/tasks/<id>/`      | Delete a task              |

---

## 🧪 Testing

Run all tests:

```bash
pytest -q
```

With Docker:

```bash
docker compose exec web pytest -q
```

---

## 👤 Author

**Your Name**  
[GitHub](https://github.com/AlexM1405/AlexM1405) • [LinkedIn](https://www.linkedin.com/in/alejandro-mora-developer/)

---


