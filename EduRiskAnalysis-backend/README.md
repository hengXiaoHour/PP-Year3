# EduRisk Analytics Backend API

This is the Lab 10 FastAPI backend for EduRisk Analytics.

## Description

This backend provides basic API endpoints for student records and dashboard summaries, plus a validated risk-check endpoint.

## Tools

- Python
- FastAPI
- Uvicorn
- Swagger UI
- SQLAlchemy
- SQLite

## How to Run

```bash
uvicorn main:app --reload
```

## Local API URL

```text
http://127.0.0.1:8000
```

## Swagger Documentation

```text
http://127.0.0.1:8000/docs
```

## Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API home information |
| GET | `/students` | Get all students |
| GET | `/summary` | Get dashboard summary |
| GET | `/students/{student_id}` | Get one student by ID |
| GET | `/courses/{course_name}` | Get students by course |
| GET | `/filter-students` | Filter students using query parameters |
| POST | `/risk-check` | Validate risk-check input and return a risk result |
| GET | `/db/students` | Read all students from database |
| GET | `/db/students/{student_id}` | Read one student from database |
| POST | `/db/students` | Add a new student to database |

## Example Query URLs

```text
/filter-students?course=Python
/filter-students?risk_level=High%20Risk
/filter-students?course=Web%20App&risk_level=High%20Risk
```

## Course Note

This lab focuses on GET endpoints, routing, JSON responses, path parameters, query parameters, and Swagger UI.

Pydantic schemas, POST requests, database integration, authentication, testing, and ML model serving will be covered in later labs.

## Lab 09 Update: Pydantic Schemas and Validation

In Lab 09, this backend was extended with a validated POST endpoint.

New endpoint:

| Method | Endpoint | Description |
|---|---|---|
| POST | `/risk-check` | Validate risk-check input and return a risk result |

## Request Body Example

```json
{
  "student_name": "Sok Dara",
  "course": "Web App",
  "score": 85,
  "attendance": 90,
  "study_hours": 12,
  "notes": "Optional note"
}
```

## Validation Rules

| Field | Type | Rule |
|---|---|---|
| `student_name` | string | required, not empty |
| `course` | string | required, not empty |
| `score` | integer | 0 to 100 |
| `attendance` | integer | 0 to 100 |
| `study_hours` | integer | 0 or greater |
| `notes` | string or null | optional |

## Risk Rules

```text
High Risk:
score < 60 OR attendance < 70

Medium Risk:
score < 75 OR attendance < 80

Low Risk:
otherwise
```

## Swagger Documentation

```text
http://127.0.0.1:8000/docs
```

## Lab 10 Update: Database Integration

In Lab 10, this backend was extended with SQLite database integration using SQLAlchemy.

## Database

```text
SQLite database file:
edurisk.db
```

## New Database Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/db/students` | Read all students from database |
| GET | `/db/students/{student_id}` | Read one student from database |
| POST | `/db/students` | Add a new student to database |

## New Student Request Body

```json
{
  "student_id": "S006",
  "student_name": "Srey Neang",
  "course": "Web App",
  "score": 78,
  "attendance": 82,
  "study_hours": 9,
  "risk_level": "Low Risk"
}
```

## Validation Rules

| Field | Type | Rule |
|---|---|---|
| `student_id` | string | required, unique |
| `student_name` | string | required, not empty |
| `course` | string | required, not empty |
| `score` | integer | 0 to 100 |
| `attendance` | integer | 0 to 100 |
| `study_hours` | integer | 0 or greater |
| `risk_level` | string | required |

## Swagger Documentation

```text
http://127.0.0.1:8000/docs
```
