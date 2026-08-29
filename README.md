# 🍽️ Food Analytics Backend

A multi-tenant food order analytics backend built with **Django** and **Django REST Framework**.

This project was implemented as a backend hiring task and follows a layered architecture (**View → Service → Repository**) with JWT authentication, tenant isolation, analytics APIs, and automated tests.

---

## ✨ Features

* JWT Authentication (Access & Refresh Token)
* Multi-Tenant data isolation using `X-Tenant-Id`
* Food order analytics APIs
* Daily order time series
* Health check endpoint
* Layered architecture (View → Service → Repository)
* Seed script for demo data
* Pytest test suite

---

## 🏗️ Architecture

The request flow is intentionally separated into independent layers:

```text
Client
   │
   ▼
View (DRF)
   │
   ▼
Service
   │
   ▼
Repository
   │
   ▼
Database
```

### Layer responsibilities

| Layer      | Responsibility                    |
| ---------- | --------------------------------- |
| View       | Receive request & return response |
| Service    | Business logic                    |
| Repository | Database queries                  |
| Database   | Data persistence                  |

---

## 🧩 Project Structure

```text
food-analytics-backend/
│
├── analytics/
├── authentication/
├── config/
├── customers/
├── orders/
├── repositories/
├── scripts/
├── services/
├── tenants/
├── docs/
│
├── manage.py
├── requirements.txt
├── pytest.ini
└── README.md
```

---

## 🛠 Tech Stack

* Python
* Django
* Django REST Framework
* JWT Authentication
* SQLite (Development)
* Pytest

> **Note:** The architecture is PostgreSQL-ready. SQLite is used only for development.

---

## 🔐 Authentication

Login endpoint:

```http
POST /auth/login/
```

Example request:

```json
{
  "username": "admin",
  "password": "password"
}
```

Response:

```json
{
  "access": "JWT_ACCESS_TOKEN",
  "refresh": "JWT_REFRESH_TOKEN"
}
```

Use the access token in requests:

```text
Authorization: Bearer <access_token>
```

---

## 🏢 Multi-Tenant

Each restaurant is treated as an independent tenant.

Example header:

```text
X-Tenant-Id: 1
```

All analytics endpoints return data only for the selected tenant.

---

## 📊 API Endpoints

| Method | Endpoint                        | Description           |
| ------ | ------------------------------- | --------------------- |
| POST   | `/auth/login/`                  | User login            |
| GET    | `/health/`                      | Health check          |
| GET    | `/analytics/overview/`          | Order status summary  |
| GET    | `/analytics/orders/timeseries/` | Daily order analytics |

---

## 🚀 Installation (Windows)

Clone the repository:

```bash
git clone https://github.com/m3612434756-spec/food-analytics-backend.git
cd food-analytics-backend
```

Create virtual environment:

```bash
python -m venv .venv
```

Activate:

```powershell
.\\.venv\\Scripts\\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run migrations:

```bash
python manage.py migrate
```

Run development server:

```bash
python manage.py runserver
```

---

## 🌱 Seed Demo Data

Generate sample data:

```bash
python scripts/seed.py
```

---

## 🧪 Running Tests

Execute the test suite:

```bash
pytest
```

Expected result:

```text
3 passed
```

---

## 💾 Database

Development database:

* SQLite

Production-ready architecture:

* PostgreSQL

The project uses Django ORM, so switching to PostgreSQL mainly requires updating the database configuration.

---

## 📌 Git History

This repository follows meaningful commit messages using a conventional style:

* `chore(setup)` — Project initialization
* `feat(api)` — Backend implementation
* `feat(analytics)` — Analytics & tenant features
* `docs(project)` — Documentation improvements

---

## 👨‍💻 Author

**Mohammad**

Backend Developer (Django / Django REST Framework)
