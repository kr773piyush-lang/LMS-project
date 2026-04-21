# School Management API Documentation

## Authentication Endpoints

### Base URL
```
http://localhost:5000/api/auth
```

### User Roles
- `admin` - Administrator with full access
- `head_teacher` - Head teacher role
- `teacher` - Teacher role
- `student` - Student role (default)

---

## 1. Register User
**POST** `/register`

Create a new user account.

**Request Body:**
```json
{
  "username": "string (required)",
  "email": "string (required)",
  "password": "string (required, min 6 characters)",
  "first_name": "string (required)",
  "last_name": "string (required)",
  "role": "string (optional, default: 'student')"
}
```

**Example Request:**
```json
{
  "username": "john_doe",
  "email": "john@example.com",
  "password": "password123",
  "first_name": "John",
  "last_name": "Doe",
  "role": "student"
}
```

**Success Response (201):**
```json
{
  "success": true,
  "message": "User registered successfully",
  "user": {
    "id": 1,
    "username": "john_doe",
    "email": "john@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "role": "student",
    "is_active": true,
    "created_at": "2024-04-21T10:00:00"
  }
}
```

**Error Responses:**
- 400: Missing required fields or invalid password length
- 409: Username or email already exists

---

## 2. Login User
**POST** `/login`

Authenticate user and get JWT access token.

**Request Body:**
```json
{
  "username": "string (required)",
  "password": "string (required)"
}
```

**Example Request:**
```json
{
  "username": "john_doe",
  "password": "password123"
}
```

**Success Response (200):**
```json
{
  "success": true,
  "message": "Login successful",
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "user": {
    "id": 1,
    "username": "john_doe",
    "email": "john@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "role": "student",
    "is_active": true,
    "created_at": "2024-04-21T10:00:00"
  }
}
```

**Error Responses:**
- 400: Missing username or password
- 401: Invalid credentials
- 403: User account is inactive

---

## 3. Get Current User Profile
**GET** `/profile`

Get authenticated user's profile information.

**Headers:**
```
Authorization: Bearer <access_token>
```

**Success Response (200):**
```json
{
  "success": true,
  "user": {
    "id": 1,
    "username": "john_doe",
    "email": "john@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "role": "student",
    "is_active": true,
    "created_at": "2024-04-21T10:00:00"
  }
}
```

**Error Responses:**
- 401: Invalid or missing token
- 404: User not found

---

## 4. Logout User
**POST** `/logout`

Logout user (client removes token).

**Headers:**
```
Authorization: Bearer <access_token>
```

**Success Response (200):**
```json
{
  "success": true,
  "message": "Logout successful. Please remove the token from client."
}
```

---

## 5. Get All Users
**GET** `/users`

Get all users in the system (admin only).

**Headers:**
```
Authorization: Bearer <access_token>
```

**Success Response (200):**
```json
{
  "success": true,
  "users": [
    {
      "id": 1,
      "username": "john_doe",
      "email": "john@example.com",
      "first_name": "John",
      "last_name": "Doe",
      "role": "student",
      "is_active": true,
      "created_at": "2024-04-21T10:00:00"
    }
  ]
}
```

**Error Responses:**
- 401: Invalid or missing token
- 403: Admin privileges required

---

## 6. Get Specific User
**GET** `/users/<user_id>`

Get a specific user's profile (own profile or admin access).

**Headers:**
```
Authorization: Bearer <access_token>
```

**Success Response (200):**
```json
{
  "success": true,
  "user": {
    "id": 1,
    "username": "john_doe",
    "email": "john@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "role": "student",
    "is_active": true,
    "created_at": "2024-04-21T10:00:00"
  }
}
```

**Error Responses:**
- 401: Invalid or missing token
- 403: Access denied
- 404: User not found

---

## 7. Update User
**PUT** `/users/<user_id>`

Update user information (own profile or admin).

**Headers:**
```
Authorization: Bearer <access_token>
```

**Request Body:**
```json
{
  "first_name": "string (optional)",
  "last_name": "string (optional)",
  "email": "string (optional)",
  "role": "string (optional, admin only)"
}
```

**Example Request:**
```json
{
  "first_name": "Jonathan",
  "email": "jonathan@example.com"
}
```

**Success Response (200):**
```json
{
  "success": true,
  "message": "User updated successfully",
  "user": {
    "id": 1,
    "username": "john_doe",
    "email": "jonathan@example.com",
    "first_name": "Jonathan",
    "last_name": "Doe",
    "role": "student",
    "is_active": true,
    "created_at": "2024-04-21T10:00:00"
  }
}
```

**Error Responses:**
- 400: Invalid role or validation error
- 401: Invalid or missing token
- 403: Access denied or insufficient privileges
- 404: User not found
- 409: Email already in use

---

## Authentication Flow

### Registration → Login → API Access

```
1. User calls /register
   ↓
2. User calls /login with credentials
   ↓
3. Get access_token from response
   ↓
4. Use token in Authorization header: Bearer <token>
   ↓
5. Access protected endpoints
   ↓
6. (Optional) Call /logout to invalidate token
```

### Using JWT Token in Protected Endpoints

All protected endpoints require the JWT token in the Authorization header:

```
GET /api/auth/profile
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

---

## User Model Methods

The User model includes helper methods:

- `user.set_password(password)` - Hash and set password
- `user.verify_password(password)` - Verify password
- `user.is_admin()` - Check if user is admin
- `user.is_head_teacher()` - Check if user is head teacher
- `user.is_teacher()` - Check if user is teacher
- `user.is_student()` - Check if user is student
- `user.to_dict()` - Convert user to dictionary

---

## Example Usage with Frontend (JavaScript)

### Register
```javascript
const register = async () => {
  const response = await fetch('http://localhost:5000/api/auth/register', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      username: 'john_doe',
      email: 'john@example.com',
      password: 'password123',
      first_name: 'John',
      last_name: 'Doe',
      role: 'student'
    })
  });
  return await response.json();
};
```

### Login
```javascript
const login = async (username, password) => {
  const response = await fetch('http://localhost:5000/api/auth/login', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ username, password })
  });
  const data = await response.json();
  if (data.success) {
    localStorage.setItem('access_token', data.access_token);
  }
  return data;
};
```

### Get Profile
```javascript
const getProfile = async () => {
  const token = localStorage.getItem('access_token');
  const response = await fetch('http://localhost:5000/api/auth/profile', {
    method: 'GET',
    headers: { 'Authorization': `Bearer ${token}` }
  });
  return await response.json();
};
```

### Logout
```javascript
const logout = async () => {
  const token = localStorage.getItem('access_token');
  await fetch('http://localhost:5000/api/auth/logout', {
    method: 'POST',
    headers: { 'Authorization': `Bearer ${token}` }
  });
  localStorage.removeItem('access_token');
};
```
