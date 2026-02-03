from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import uvicorn
from datetime import datetime

app = FastAPI(title="Student Management API", version="1.0.0")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Data Models
class Student(BaseModel):
    id: Optional[int] = None
    name: str
    email: str
    course: str
    enrollment_date: str

# In-memory database (for demo purposes)
students_db = [
    {
        "id": 1,
        "name": "Alice Johnson",
        "email": "alice@example.com",
        "course": "Computer Science",
        "enrollment_date": "2024-01-15"
    },
    {
        "id": 2,
        "name": "Bob Smith",
        "email": "bob@example.com",
        "course": "Data Science",
        "enrollment_date": "2024-02-20"
    },
    {
        "id": 3,
        "name": "Charlie Brown",
        "email": "charlie@example.com",
        "course": "Web Development",
        "enrollment_date": "2024-03-10"
    }
]

# Routes
@app.get("/")
def read_root():
    return {
        "message": "Welcome to Student Management API",
        "version": "1.0.0",
        "endpoints": {
            "students": "/api/students",
            "health": "/health"
        }
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat()
    }

@app.get("/api/students", response_model=List[Student])
def get_students():
    """Get all students"""
    return students_db

@app.get("/api/students/{student_id}", response_model=Student)
def get_student(student_id: int):
    """Get a specific student by ID"""
    student = next((s for s in students_db if s["id"] == student_id), None)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student

@app.post("/api/students", response_model=Student)
def create_student(student: Student):
    """Create a new student"""
    # Generate new ID
    new_id = max([s["id"] for s in students_db]) + 1 if students_db else 1
    student_dict = student.dict()
    student_dict["id"] = new_id
    students_db.append(student_dict)
    return student_dict

@app.put("/api/students/{student_id}", response_model=Student)
def update_student(student_id: int, student: Student):
    """Update an existing student"""
    for idx, s in enumerate(students_db):
        if s["id"] == student_id:
            student_dict = student.dict()
            student_dict["id"] = student_id
            students_db[idx] = student_dict
            return student_dict
    raise HTTPException(status_code=404, detail="Student not found")

@app.delete("/api/students/{student_id}")
def delete_student(student_id: int):
    """Delete a student"""
    for idx, s in enumerate(students_db):
        if s["id"] == student_id:
            deleted_student = students_db.pop(idx)
            return {"message": "Student deleted successfully", "student": deleted_student}
    raise HTTPException(status_code=404, detail="Student not found")

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
