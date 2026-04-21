# Quick Start Guide

## 🚀 Quick Setup (5 minutes)

### Option 1: Manual Setup

#### Backend Setup
```bash
cd backend
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

pip install -r requirements.txt
cp .env.example .env
python main.py
```

API will run on: `http://localhost:5000`

#### Frontend Setup (in new terminal)
```bash
cd frontend
npm install
cp .env.example .env
npm start
```

App will open on: `http://localhost:3000`

### Option 2: Docker Setup
```bash
docker-compose up --build
```

Access:
- Frontend: `http://localhost`
- API: `http://localhost:5000`

---

## 📋 Default Credentials (for testing)

You can register a new account or use test credentials.

---

## 📁 What's Next?

1. **Backend Customization**
   - Add more models in `backend/app/models/`
   - Create new routes in `backend/app/routes/`
   - Implement business logic in `backend/app/controllers/`

2. **Frontend Customization**
   - Create new pages in `frontend/src/pages/`
   - Add components in `frontend/src/components/`
   - Implement services in `frontend/src/services/`

3. **Database Setup**
   - Create `.env` file with your database URL
   - Tables will be created automatically on first run
   - For production, use MySQL or PostgreSQL

4. **Deployment**
   - See [DOCKER.md](./DOCKER.md) for containerization
   - See individual READMEs for deployment guides

---

## 🔧 Useful Commands

### Backend
```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate environment
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux

# Install dependencies
pip install -r requirements.txt

# Run application
python main.py

# Run tests
pytest
```

### Frontend
```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm start

# Build for production
npm run build

# Run tests
npm test
```

---

## 📚 Documentation

- [Backend README](./backend/README.md)
- [Frontend README](./frontend/README.md)
- [Docker Setup](./DOCKER.md)

---

## 🆘 Troubleshooting

### Backend Issues
- **Port 5000 already in use**: Change `API_PORT` in `.env`
- **Database connection error**: Check `DATABASE_URL` in `.env`
- **Missing dependencies**: Run `pip install -r requirements.txt` again

### Frontend Issues
- **Port 3000 already in use**: Set `PORT=3001` and run again
- **API connection error**: Check `REACT_APP_API_URL` in `.env`
- **Module not found**: Run `npm install` in frontend folder

---

## 🎯 Next Steps

1. Customize the database models for your needs
2. Add more API endpoints as required
3. Enhance frontend pages with more features
4. Implement role-based access control
5. Add payment integration if needed
6. Set up email notifications
7. Implement advanced reporting

Happy coding! 🎓
