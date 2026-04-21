# School Management System

A comprehensive web application for managing school operations including student information, teacher details, class management, and attendance tracking.

## Tech Stack

### Backend
- **Framework**: Python Flask
- **ORM**: SQLAlchemy
- **Database**: SQL (MySQL, PostgreSQL, or SQLite)
- **Authentication**: JWT (JSON Web Tokens)
- **API**: RESTful API

### Frontend
- **Framework**: React 18
- **Routing**: React Router v6
- **State Management**: Context API
- **HTTP Client**: Axios
- **Styling**: CSS3

## Project Structure

```
school-management/
├── backend/                    # Python Flask API
│   ├── app/
│   │   ├── models/            # Database models
│   │   ├── routes/            # API endpoints
│   │   ├── controllers/       # Business logic
│   │   ├── middlewares/       # Custom middleware
│   │   └── utils/             # Utility functions
│   ├── config/                # Configuration files
│   ├── migrations/            # Database migrations
│   ├── tests/                 # Unit tests
│   ├── main.py               # Entry point
│   ├── requirements.txt       # Python dependencies
│   └── .env.example          # Environment variables
│
└── frontend/                   # React Application
    ├── public/                # Static files
    ├── src/
    │   ├── components/       # Reusable components
    │   ├── pages/            # Page components
    │   ├── services/         # API service layer
    │   ├── context/          # React context
    │   ├── hooks/            # Custom hooks
    │   ├── utils/            # Utility functions
    │   ├── styles/           # CSS files
    │   ├── App.js            # Main component
    │   └── index.js          # Entry point
    ├── package.json          # Dependencies
    └── .env.example          # Environment variables
```

## Features

### Backend Features
- **User Management**: Registration, Login, Role-based access (Admin, Teacher, Student, Parent)
- **Student Management**: CRUD operations for student profiles
- **Teacher Management**: CRUD operations for teacher details
- **Class Management**: Manage classes and sections
- **Attendance Tracking**: Mark and track student attendance
- **Database**: Relational database with SQLAlchemy ORM
- **Security**: JWT-based authentication, password hashing
- **API**: RESTful endpoints with CORS support

### Frontend Features
- **Authentication**: Login and Registration pages
- **Dashboard**: Overview of system functions
- **Student Management**: View and manage students
- **Teacher Management**: Manage teacher information
- **Class Management**: Organize classes
- **Responsive Design**: Mobile-friendly interface
- **State Management**: Context API for authentication
- **Protected Routes**: Role-based access control

## Getting Started

### Prerequisites
- Python 3.8+ (Backend)
- Node.js 14+ (Frontend)
- npm or yarn (Frontend)
- SQL Database (MySQL, PostgreSQL, or SQLite)

### Backend Setup

1. Navigate to backend folder:
   ```
   cd backend
   ```

2. Create virtual environment:
   ```
   python -m venv venv
   source venv/Scripts/activate  # Windows
   # or
   source venv/bin/activate      # macOS/Linux
   ```

3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

4. Create `.env` file:
   ```
   cp .env.example .env
   ```

5. Configure environment variables in `.env`

6. Run the application:
   ```
   python main.py
   ```

The API will be available at `http://localhost:5000`

### Frontend Setup

1. Navigate to frontend folder:
   ```
   cd frontend
   ```

2. Install dependencies:
   ```
   npm install
   ```

3. Create `.env` file:
   ```
   cp .env.example .env
   ```

4. Configure environment variables in `.env`

5. Start development server:
   ```
   npm start
   ```

The application will open at `http://localhost:3000`

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user
- `GET /api/auth/profile` - Get user profile

### Students
- `GET /api/students` - List all students
- `GET /api/students/<id>` - Get student details
- `POST /api/students` - Create student
- `PUT /api/students/<id>` - Update student
- `DELETE /api/students/<id>` - Delete student

### Teachers
- `GET /api/teachers` - List all teachers
- `GET /api/teachers/<id>` - Get teacher details
- `POST /api/teachers` - Create teacher

### Classes
- `GET /api/classes` - List all classes
- `GET /api/classes/<id>` - Get class details
- `POST /api/classes` - Create class
- `PUT /api/classes/<id>` - Update class

## Database Models

### User
- id, username, email, password_hash, first_name, last_name, role, is_active, created_at, updated_at

### Student
- id, user_id, roll_number, class_id, date_of_birth, phone, address, parent_name, parent_phone

### Teacher
- id, user_id, employee_id, subject, phone, qualification, experience_years

### Class
- id, name, section, class_teacher_id, total_strength

### Subject
- id, name, code, description

### Attendance
- id, student_id, class_id, date, status, remarks, marked_by

## Configuration

### Backend Configuration (.env)
```
FLASK_ENV=development
SECRET_KEY=your_secret_key
DATABASE_URL=sqlite:///school_management.db
JWT_SECRET_KEY=your_jwt_secret
API_PORT=5000
CORS_ORIGINS=http://localhost:3000
```

### Frontend Configuration (.env)
```
REACT_APP_API_URL=http://localhost:5000
REACT_APP_API_TIMEOUT=10000
```

## Development

### Backend Development
- Models are in `backend/app/models/`
- Routes are organized in `backend/app/routes/`
- Business logic goes in `backend/app/controllers/`
- Database migrations in `backend/migrations/`

### Frontend Development
- Components in `frontend/src/components/`
- Pages in `frontend/src/pages/`
- API calls in `frontend/src/services/`
- Styles in `frontend/src/styles/`

## Security Considerations

- Always use strong SECRET_KEY and JWT_SECRET_KEY in production
- Change default database URL for production
- Implement proper input validation on backend
- Use HTTPS in production
- Implement rate limiting for API endpoints
- Regular security audits and updates

## Future Enhancements

- Grades and assessment management
- Parent portal
- Email notifications
- Online class integration
- Mobile applications
- Advanced reporting and analytics
- Payment integration
- Multi-language support

## Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For support, email support@schoolmanagement.com or create an issue in the repository.

---

**Happy Coding!** 🎓
