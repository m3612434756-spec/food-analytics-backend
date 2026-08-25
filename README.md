# Food Analytics API

RESTful backend for multi-tenant food order analytics.

## Tech Stack

- Python 3.14
- Django 6
- Django REST Framework
- JWT Authentication
- SQLite (Development)
- PostgreSQL (Production)

## Features

- Multi-Tenant Architecture
- JWT Login
- Customer Management
- Order Management
- Analytics Overview
- Repository Pattern
- Service Layer

## Installation

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## API

### Login

POST /auth/login/

### Analytics

GET /analytics/overview/

Requires JWT Bearer Token.

## Project Structure

config/
analytics/
customers/
orders/
tenants/
repositories/
services/
authentication/