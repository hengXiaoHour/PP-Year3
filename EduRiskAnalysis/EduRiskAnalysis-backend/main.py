from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(
    title="EduRisk Analytics API",
    description="A beginner FastAPI backend for EduRisk Analytics.",
    version="1.0.0"
)


class RiskCheckRequest(BaseModel):
    student_name: str = Field(
        min_length=1,
        description="Student full name"
    )
    course: str = Field(
        min_length=1,
        description="Course name"
    )
    score: int = Field(
        ge=0,
        le=100,
        description="Student score from 0 to 100"
    )
    attendance: int = Field(
        ge=0,
        le=100,
        description="Attendance percentage from 0 to 100"
    )
    study_hours: int = Field(
        ge=0,
        description="Weekly study hours"
    )
    notes: str | None = Field(
        default=None,
        description="Optional note about the student"
    )

students = [
    {
        "student_id": "S001",
        "student_name": "Sok Dara",
        "course": "Web App",
        "score": 85,
        "attendance": 90,
        "study_hours": 12,
        "risk_level": "Low Risk"
    },
    {
        "student_id": "S002",
        "student_name": "Chan Sophea",
        "course": "Python",
        "score": 68,
        "attendance": 75,
        "study_hours": 8,
        "risk_level": "Medium Risk"
    },
    {
        "student_id": "S003",
        "student_name": "Vuthy",
        "course": "Statistics",
        "score": 45,
        "attendance": 55,
        "study_hours": 4,
        "risk_level": "High Risk"
    },
    {
        "student_id": "S004",
        "student_name": "Malis",
        "course": "Python",
        "score": 92,
        "attendance": 95,
        "study_hours": 15,
        "risk_level": "Low Risk"
    },
    {
        "student_id": "S005",
        "student_name": "Rithy",
        "course": "Web App",
        "score": 52,
        "attendance": 58,
        "study_hours": 5,
        "risk_level": "High Risk"
    }
]


@app.get("/")
def home():
    return {
        "message": "EduRisk Analytics API is running",
        "version": "Lab 09",
        "status": "success",
        "available_endpoints": [
            "/students",
            "/summary",
            "/students/{student_id}",
            "/courses/{course_name}",
            "/filter-students",
            "/risk-check",
            "/docs"
        ]
    }


@app.get("/students")
def get_students():
    return {
        "status": "success",
        "count": len(students),
        "students": students
    }


@app.get("/summary")
def get_summary():
    total_students = len(students)
    average_score = sum(s["score"] for s in students) / total_students
    average_attendance = sum(s["attendance"] for s in students) / total_students
    high_risk_count = sum(
        1 for s in students if s["risk_level"] == "High Risk"
    )

    return {
        "status": "success",
        "total_students": total_students,
        "average_score": round(average_score, 2),
        "average_attendance": round(average_attendance, 2),
        "high_risk_students": high_risk_count
    }


@app.get("/students/{student_id}")
def get_student_by_id(student_id: str):
    for student in students:
        if student["student_id"] == student_id:
            return {
                "status": "success",
                "student": student
            }

    return {
        "status": "error",
        "message": "Student not found"
    }


@app.get("/courses/{course_name}")
def get_students_by_course(course_name: str):
    results = [
        student for student in students
        if student["course"].lower() == course_name.lower()
    ]

    return {
        "status": "success",
        "course": course_name,
        "count": len(results),
        "students": results
    }


@app.get("/filter-students")
def filter_students(
    course: str | None = None,
    risk_level: str | None = None
):
    results = students

    if course:
        results = [
            student for student in results
            if student["course"].lower() == course.lower()
        ]

    if risk_level:
        results = [
            student for student in results
            if student["risk_level"].lower() == risk_level.lower()
        ]

    return {
        "status": "success",
        "filters": {
            "course": course,
            "risk_level": risk_level
        },
        "count": len(results),
        "students": results
    }


@app.post("/risk-check")
def risk_check(data: RiskCheckRequest):
    if data.score < 60 or data.attendance < 70:
        risk_level = "High Risk"
        message = "Student needs urgent academic support."
        recommendation = "Schedule advising and review attendance."
    elif data.score < 75 or data.attendance < 80:
        risk_level = "Medium Risk"
        message = "Student may need additional monitoring."
        recommendation = "Encourage study planning and follow-up."
    else:
        risk_level = "Low Risk"
        message = "Student appears on track."
        recommendation = "Continue regular monitoring."

    return {
        "status": "success",
        "student_name": data.student_name,
        "course": data.course,
        "score": data.score,
        "attendance": data.attendance,
        "study_hours": data.study_hours,
        "risk_level": risk_level,
        "message": message,
        "recommendation": recommendation,
        "notes": data.notes
    }
