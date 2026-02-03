# 🚀 Student Management App - Deployment Demo

A full-stack student management application built with **FastAPI** (Python) and **React** (Vite). This project demonstrates modern web development practices and cloud deployment.

## 📋 Table of Contents
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Local Development](#local-development)
- [Deployment](#deployment)
- [API Documentation](#api-documentation)
- [Contributing](#contributing)

## ✨ Features

- ✅ **CRUD Operations**: Create, Read, Update, Delete students
- ✅ **RESTful API**: Well-structured FastAPI backend
- ✅ **Modern UI**: React with Vite for fast development
- ✅ **Cloud Ready**: Configured for Render and Vercel deployment
- ✅ **CORS Enabled**: Frontend-backend communication
- ✅ **Type Safety**: Pydantic models for data validation

## 🛠️ Tech Stack

### Backend
- **FastAPI** - Modern Python web framework
- **Uvicorn** - ASGI server
- **Pydantic** - Data validation

### Frontend
- **React 19** - UI library
- **Vite** - Build tool and dev server
- **JavaScript** - Programming language

### Deployment
- **Render** - Backend hosting (free tier)
- **Vercel** - Frontend hosting (free tier)
- **GitHub** - Version control

## 📁 Project Structure

```
deployment-demo/
├── backend/              # FastAPI Backend
│   ├── main.py          # Main application
│   ├── requirements.txt # Python dependencies
│   ├── render.yaml      # Render configuration
│   └── .gitignore
│
└── frontend/            # React Frontend
    ├── src/             # Source code
    ├── package.json     # Node dependencies
    ├── vite.config.js   # Vite configuration
    ├── .env.example     # Environment template
    └── .gitignore
```

## 💻 Local Development

### Prerequisites
- Python 3.11+
- Node.js 18+
- Git

### Backend Setup

```bash
# Navigate to backend folder
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run development server
uvicorn main:app --reload
```

Backend will run at: `http://localhost:8000`

### Frontend Setup

```bash
# Navigate to frontend folder
cd frontend

# Install dependencies
npm install

# Create .env file
copy .env.example .env  # Windows
cp .env.example .env    # Mac/Linux

# Run development server
npm run dev
```

Frontend will run at: `http://localhost:5173`

## 🚀 Deployment

This project is configured for easy deployment to cloud platforms.

### 📚 Deployment Guides

We've created comprehensive guides for students:

1. **[Complete Deployment Guide](./deployment_guide.md)** - Step-by-step instructions for deploying to Render and Vercel
2. **[Quick Reference](./quick_reference.md)** - Essential commands and troubleshooting
3. **[Architecture Diagrams](./architecture_diagrams.md)** - Visual representation of deployment flow
4. **[Assessment Rubric](./assessment_rubric.md)** - Grading criteria for instructors

### Quick Deployment Steps

1. **Push to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin <your-repo-url>
   git push -u origin main
   ```

2. **Deploy Backend to Render**
   - Connect GitHub repository
   - Set root directory to `backend`
   - Deploy automatically

3. **Deploy Frontend to Vercel**
   - Connect GitHub repository
   - Set root directory to `frontend`
   - Add environment variable: `VITE_API_URL=<your-render-url>`
   - Deploy automatically

### Live Demo

- **Backend API**: [Your Render URL]
- **Frontend App**: [Your Vercel URL]

## 📖 API Documentation

### Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | API information |
| GET | `/health` | Health check |
| GET | `/api/students` | Get all students |
| GET | `/api/students/{id}` | Get student by ID |
| POST | `/api/students` | Create new student |
| PUT | `/api/students/{id}` | Update student |
| DELETE | `/api/students/{id}` | Delete student |

### Example Request

```bash
# Get all students
curl https://your-api.onrender.com/api/students

# Create new student
curl -X POST https://your-api.onrender.com/api/students \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "email": "john@example.com",
    "course": "Computer Science",
    "enrollment_date": "2024-01-15"
  }'
```

## 🎓 For Students

This project is designed as a learning resource for understanding:
- Full-stack web development
- RESTful API design
- Git version control
- Cloud deployment
- Environment configuration

### Learning Path

1. ✅ Understand the code locally
2. ✅ Set up Git and GitHub
3. ✅ Deploy backend to Render
4. ✅ Deploy frontend to Vercel
5. ✅ Test the live application

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is created for educational purposes.

## 🆘 Support

- Check the [Deployment Guide](./deployment_guide.md) for detailed instructions
- Review [Quick Reference](./quick_reference.md) for common commands
- See [Troubleshooting](./deployment_guide.md#troubleshooting) section for common issues

---

**Built with ❤️ for learning and teaching web development**
