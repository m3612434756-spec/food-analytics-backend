# Food Analytics API

Backend hiring task implemented with Django REST Framework.

## Tech Stack

- Python 3.14
- Django
- Django REST Framework
- SQLite (Development)
- JWT Authentication

## Architecture

View → Service → Repository → Database

## Run

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Seed Data

```powershell
python scripts/seed.py
```

## Endpoints

| Method | URL |
|---|---|
| GET | /health/ |
| POST | /auth/login/ |
| GET | /analytics/overview/ |
| GET | /analytics/orders/timeseries/ |

## Tests

```powershell
pytest
```