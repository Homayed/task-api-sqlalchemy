
from fastapi import FastAPI , Depends , HTTPException
from sqlalchemy.orm import Session
from database import get_db, Base , engine
from models import Task
from schemas import TaskCreate, TaskResponse

app =  FastAPI()

def create_tasks_table():
    Base.metadata.create_all(bind= engine)

create_tasks_table()

@app.get("/")
def home():
    return {
        "Message": "Task API is running"
    }

@app.get("/tasks/")
def get_tasks(skip:int = 0, limit: int = 10, priority: str = None, completed: bool = None, db:Session = Depends(get_db)):
    query = db.query(Task)

    if priority is not None:
        query = query.filter(Task.priority == priority)

    if completed is not None:
        query = query.filter(Task.completed == completed)

    tasks = query.offset(skip).limit(limit).all()

    return {
        "message": "tasks shown successfully",
        "tasks": tasks
    }

@app.post("/tasks/")
def add_task(task:TaskCreate, db:Session= Depends(get_db)):
    new_task = Task(title= task.title,
                    description = task.description,
                    completed = task.completed ,
                    priority = task.priority
                    )
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return {
        "message": "Task added successfully",
        "task": new_task
    }

@app.get("/tasks/{task_id}")
def get_task_by_id(task_id:int, db:Session = Depends(get_db)):
    required_task = db.query(Task).filter(Task.id == task_id).first()
    if required_task is None:
        raise HTTPException(status_code = 404 , detail= "task not found")
    return {
        "message": "Task shown with ID successfully",
        "task": required_task
    }

@app.delete("/tasks/{task_id}")
def delete_task_by_id(task_id:int, db:Session = Depends(get_db)):
    required_task = db.query(Task).filter(Task.id == task_id).first()
    if required_task is None:
        raise HTTPException(status_code = 404 , detail= "task not found")
    db.delete(required_task)
    db.commit()
    return {
        "message": "Task deleted successfully",
    }

@app.put("/tasks/{task_id}")
def update_task(task_id:int, task:TaskCreate, db:Session = Depends(get_db)):
    updated_task = db.query(Task).filter(Task.id == task_id).first()
    if updated_task is None:
        raise HTTPException(status_code = 404 , detail= "task not found")
    updated_task.title = task.title
    updated_task.description = task.description
    updated_task.completed = task.completed
    updated_task.priority = task.priority
    db.commit()
    db.refresh(updated_task)
    return {
        "message": "Task updated successfully",
        "updated_task": updated_task
    }











