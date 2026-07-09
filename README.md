# Student Management API

A beginner-friendly REST API built using FastAPI and PostgreSQL.

## Features

- User Registration
- JWT Authentication
- Password Hashing (bcrypt)
- OAuth2 Authentication
- Role-Based Authorization (RBAC)
- Admin CRUD
- User CRUD
- PostgreSQL
- SQLAlchemy ORM

## Tech Stack

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- JWT
- Passlib
- OAuth2

## Installation

```bash
git clone <repository-url>

cd student_api

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt

uvicorn app.main:app --reload
```

API Documentation

```
http://127.0.0.1:8000/docs
```