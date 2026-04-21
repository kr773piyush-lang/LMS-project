# School Management System - Frontend

Modern React-based frontend for managing school operations.

## Setup Instructions

1. Install dependencies:
   ```
   npm install
   ```

2. Configure environment:
   ```
   cp .env.example .env
   # Edit .env with your API URL and configuration
   ```

3. Start development server:
   ```
   npm start
   ```

4. Build for production:
   ```
   npm run build
   ```

## Project Structure

```
frontend/
├── public/              # Static files
├── src/
│   ├── components/     # Reusable React components
│   ├── pages/          # Page components
│   ├── services/       # API service functions
│   ├── context/        # React context (Auth, etc.)
│   ├── hooks/          # Custom React hooks
│   ├── utils/          # Utility functions
│   ├── styles/         # CSS files
│   ├── App.js          # Main App component
│   └── index.js        # Entry point
└── package.json        # Dependencies
```

## Features

- User Authentication (Login/Register)
- Dashboard
- Student Management
- Teacher Management
- Class Management
- Attendance Tracking
- Responsive Design

## Technologies

- React 18
- React Router v6
- Axios for API calls
- CSS3 for styling
- Context API for state management
