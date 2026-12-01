# Operaciones CRUD

from sqlalchemy.orm import Session
from models import Task
from schemas import TaskCreate

# CREAR TAREA
def create_task(db: Session, task: TaskCreate):

    db_task = Task(
        title=task.title,
        description=task.description,
        completed=task.completed
    )

    db.add(db_task)
    db.commit()
    db.refresh(db_task)

    return db_task

# CONSULTAR TODAS LAS TAREAS
def get_tasks(db: Session):

    return db.query(Task).all()

# CONSULTAR UNA TAREA POR ID
def get_task(db: Session, task_id: int):

    return db.query(Task).filter(
        Task.id == task_id
    ).first()

# ACTUALIZAR UNA TAREA
def update_task(db: Session, task_id: int, task: TaskCreate):

    db_task = get_task(db, task_id)

    if db_task:

        db_task.title = task.title
        db_task.description = task.description
        db_task.completed = task.completed

        db.commit()
        db.refresh(db_task)

    return db_task

# ELIMINAR UNA TAREA
def delete_task(db: Session, task_id: int):

    db_task = get_task(db, task_id)

    if db_task:

        db.delete(db_task)
        db.commit()

    return db_task