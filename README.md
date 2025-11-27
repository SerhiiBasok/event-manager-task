# Event Manager API

## Description

Event Manager is a Django-based REST API for managing events (conferences, meetups, etc.).  
Users can create, view, update, and delete events, as well as register for them.

## Features

- Event management (CRUD)
- User registration for events
- Celery for background task processing (e.g., sending emails)
- Redis as a task broker
- PostgreSQL as the database

## Technologies

- Python 3.13
- Django 5
- Django REST Framework
- Celery
- Redis
- PostgreSQL
- Docker & Docker Compose

## Installation & Running with Docker

1. Clone the repository:

```bash
git clone https://github.com/SerhiiBasok/event-manager-task/tree/dev
cd <event-task>
```

2. Create a .env file by copying from .env.example and fill in the variables:

POSTGRES_DB=event_manager  
POSTGRES_USER=<your_user>  
POSTGRES_PASSWORD=<your_password>  
DJANGO_SECRET_KEY=<your_secret_key>

3. Run all services with Docker Compose:

```bash
docker-compose up --build
```

This will start:  
- app — Django with Gunicorn  
- db — PostgreSQL  
- redis — Redis  
- celery — Celery worker

4. Apply database migrations. Django automatically applies migrations when the app starts. To apply manually:

```bash
docker-compose exec app python manage.py migrate
```

5. Create a superuser to access the admin panel:

```bash
docker-compose exec app python manage.py createsuperuser
```

6. Check the API by opening your browser or Postman at:

```bash
http://localhost:8001/api/
```

7. Celery is connected to Redis. To run the worker, use the celery service in Docker Compose. Check task status via logs:

```bash
docker-compose logs -f celery
```

## Notes

- Use Docker Compose to start all services in the correct order.  
- For development, mount the local directory as volumes to enable live code reload.  
- Make sure all environment variables in the .env file are filled before running the services.


## Example User API Requests

- Get user account info: GET
```bash
http://localhost:8001/api/user/account/ 
```
- Update user account (full update): PUT, with JSON payload {"username": "new_name", "email": "new_email@example.com"}
```bash
http://localhost:8001/api/user/account/
```
- Update user account (partial update): PATCH, with JSON payload {"email": "new_email@example.com"}
```bash
http://localhost:8001/api/user/account/
```
- User login: POST, with JSON payload {"username": "user", "password": "pass"}
```bash
http://localhost:8001/api/user/login/
```
- User registration: POST, with JSON payload {"username": "new_user", "email": "user@example.com", "password": "pass"}
```bash
http://localhost:8001/api/user/register/
```
- Refresh JWT token: POST, with JSON payload {"refresh": "<refresh_token>"}
```bash
http://localhost:8001/api/user/token/refresh/
```
- Verify JWT token: POST, with JSON payload {"token": "<access_token>"}
```bash
http://localhost:8001/api/user/token/verify/
```

## Example API Requests

- Get all events: GET
```bash
http://localhost:8001/api/events/
```

- Create a new event: POST, with JSON payload {"title": "My Event", "description": "Event details", "date": "2025-12-01T10:00:00Z"}  
```bash
- Create a new event: POST http://localhost:8001/api/events/ with JSON payload {"title": "My Event", "description": "Event details", "date": "2025-12-01T10:00:00Z"}  
```
- Register a user for an event: POST, <event_id>/register/ with JSON payload {"user_id": 1}  
```bash
- Register a user for an event: POST http://localhost:8001/api/events/<event_id>/register/ with JSON payload {"user_id": 1}  
```
- Update an event: PUT, <event_id>/ with JSON payload {"title": "Updated Event"}
```bash
- Update an event: PUT http://localhost:8001/api/events/<event_id>/ with JSON payload {"title": "Updated Event"}  
```
- Delete an event: DELETE, <event_id>/
```bash
- Delete an event: DELETE http://localhost:8001/api/events/<event_id>/
```






