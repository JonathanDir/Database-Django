# Database Design & ORM - Progress 2

## Run Project
docker compose up -d

## Migration
docker compose exec web python manage.py makemigrations
docker compose exec web python manage.py migrate

## Create Admin
docker compose exec web python manage.py createsuperuser

## Access
http://localhost:8002
http://localhost:8002/admin

## Features
- User Role System
- Category Hierarchy
- Course & Lesson Management
- Enrollment System
- Progress Tracking
- ORM Optimization