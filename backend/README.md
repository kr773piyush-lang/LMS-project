# School Management System - Backend
# Python Flask API with SQLAlchemy ORM

## Directory Structure

```
backend/
├── app/
│   ├── models/              # Database models (User, Student, Teacher, etc.)
│   ├── routes/              # API endpoints blueprints
│   ├── controllers/         # Business logic layer
│   ├── middlewares/         # Custom middleware
│   ├── utils/              # Utility functions
│   └── __init__.py         # App factory
├── config/                 # Configuration files
├── migrations/             # Database migration files
├── tests/                  # Unit and integration tests
├── main.py                # Application entry point
├── requirements.txt       # Python dependencies
└── .env.example          # Environment variables template
```

## Setup Instructions

1. Create virtual environment:
   ```
   python -m venv venv
   source venv/Scripts/activate  # Windows
   ```

2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Configure environment:
   ```
   cp .env.example .env
   # Edit .env with your configuration
   ```

4. Run the application:
   ```
   python main.py
   ```

## API Endpoints

### Authentication
- POST /api/auth/register - Register new user
- POST /api/auth/login - Login user
- GET /api/auth/profile - Get user profile

### Students
- GET /api/students - Get all students
- GET /api/students/<id> - Get student by ID
- POST /api/students - Create student
- PUT /api/students/<id> - Update student
- DELETE /api/students/<id> - Delete student

### Teachers
- GET /api/teachers - Get all teachers
- GET /api/teachers/<id> - Get teacher by ID
- POST /api/teachers - Create teacher

### Classes
- GET /api/classes - Get all classes
- GET /api/classes/<id> - Get class by ID
- POST /api/classes - Create class
- PUT /api/classes/<id> - Update class
