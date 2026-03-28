Habit Tracker API

A production-ready backend API built using Django and Django REST Framework to track daily habits, maintain streaks, and monitor user consistency.

Features
* JWT Authentication (Login & Secure Access)
* User-specific habit management
* Daily habit tracking system
* Streak calculation logic
* Mark habit as completed (custom API)
* Prevent duplicate logs (validation)
* Filter logs by habit

Tech Stack
* Python
* Django
* Django REST Framework
* SimpleJWT

API Endpoints
Authentication
POST /api/token/
POST /api/token/refresh/

Habits
GET /api/habits/
POST /api/habits/
PUT /api/habits/{id}/
PATCH /api/habits/{id}/
DELETE /api/habits/{id}/

Logs
GET /api/logs/
GET /api/logs/?habit={id}
POST /api/logs/

Custom API
POST /api/habits/{id}/complete/

Author
Hariprakash
