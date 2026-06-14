# Task API

A simple Task Management REST API built with FastAPI, PostgreSQL, SQLAlchemy, and Pydantic.
This project was created to practice backend API development, database integration, CRUD operations, filtering, pagination, and error handling.

## Tech Stack

* Python
* FastAPI
* PostgreSQL
* SQLAlchemy
* Pydantic
* Uvicorn

## Features

* Create a new task
* Get all tasks
* Get a task by ID
* Update a task
* Delete a task
* Filter tasks by priority
* Filter tasks by completion status
* Pagination using skip and limit
* 404 error handling for missing tasks

## Project Structure

```text
task-api/
│
├── main.py
├── database.py
├── models.py
├── schemas.py
├── requirements.txt
└── README.md
```

## Database

This project uses PostgreSQL.

Database name used in development:

```text
task_db
```

The main table is:

```text
tasks
```

Task fields:

```text
id
title
description
completed
priority
```

## How to Run the Project

### 1. Clone the repository

```bash
git clone <your-repository-link>
cd <your-project-folder>
```

### 2. Create and activate virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Make sure PostgreSQL database exists

Create a PostgreSQL database named:

```text
task_db
```

### 5. Run the FastAPI server

```bash
uvicorn main:app --reload
```

### 6. Open Swagger documentation

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

### Home

```http
GET /
```

Response:

```json
{
  "Message": "Task API is running"
}
```

### Get All Tasks

```http
GET /tasks/
```

Example with filters:

```http
GET /tasks/?priority=high&completed=false
```

Example with pagination:

```http
GET /tasks/?skip=0&limit=10
```

### Create Task

```http
POST /tasks/
```

Request body:

```json
{
  "title": "Learn FastAPI",
  "description": "Practice FastAPI with PostgreSQL and SQLAlchemy",
  "completed": false,
  "priority": "high"
}
```

### Get Task by ID

```http
GET /tasks/{task_id}
```

Example:

```http
GET /tasks/1
```

### Update Task

```http
PUT /tasks/{task_id}
```

Request body:

```json
{
  "title": "Updated Task",
  "description": "This task has been updated",
  "completed": true,
  "priority": "medium"
}
```

### Delete Task

```http
DELETE /tasks/{task_id}
```

Example:

```http
DELETE /tasks/1
```

## Error Handling

If a task is not found, the API returns:

```json
{
  "detail": "task not found"
}
```

with status code:

```text
404
```

## Learning Outcome

Through this project, I practiced:

* Building REST APIs with FastAPI
* Connecting FastAPI with PostgreSQL
* Creating SQLAlchemy models
* Using Pydantic schemas
* Performing CRUD operations
* Adding filtering and pagination
* Handling 404 errors
* Testing APIs with Swagger UI

## Author

M Homayed Naser
GitHub: https://github.com/Homayed
