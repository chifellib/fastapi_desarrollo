
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session

import models
import schemas
import crud

from database import SessionLocal, engine, Base


# 1. CREAR LAS TABLAS DE LA BASE DE DATOS
Base.metadata.create_all(bind=engine)


# 2. CREAR LA APLICACIÓN FASTAPI
app = FastAPI(
    title="To-Do API",
    description="API para gestionar tareas",
    version="1.0.0"
)


# 3. CONFIGURAR CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# 4. CONEXIÓN CON LA BASE DE DATOS
def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


# 5. RUTA PRINCIPAL DE LA API
@app.get("/api")
def inicio():

    return {
        "mensaje": "Bienvenido a ToDoAPP",
        "estado": "API funcionando correctamente"
    }


# 6. CREAR UNA TAREA
@app.post("/tasks", response_model=schemas.TaskResponse)
def create_task(
    task: schemas.TaskCreate,
    db: Session = Depends(get_db)
):

    return crud.create_task(db=db, task=task)


# 7. CONSULTAR TODAS LAS TAREAS
@app.get("/tasks", response_model=list[schemas.TaskResponse])
def read_tasks(
    db: Session = Depends(get_db)
):

    tasks = crud.get_tasks(db=db)

    return tasks


# 8. CONSULTAR UNA TAREA POR SU ID
@app.get("/tasks/{task_id}", response_model=schemas.TaskResponse)
def read_task(
    task_id: int,
    db: Session = Depends(get_db)
):

    task = crud.get_task(db=db, task_id=task_id)

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Tarea no encontrada"
        )

    return task


# 9. ACTUALIZAR UNA TAREA
@app.put("/tasks/{task_id}", response_model=schemas.TaskResponse)
def update_task(
    task_id: int,
    task: schemas.TaskCreate,
    db: Session = Depends(get_db)
):

    updated_task = crud.update_task(
        db=db,
        task_id=task_id,
        task=task
    )

    if updated_task is None:
        raise HTTPException(
            status_code=404,
            detail="Tarea no encontrada"
        )

    return updated_task


# 10. ELIMINAR UNA TAREA
@app.delete("/tasks/{task_id}")
def delete_task(
    task_id: int,
    db: Session = Depends(get_db)
):

    deleted_task = crud.delete_task(
        db=db,
        task_id=task_id
    )

    if deleted_task is None:
        raise HTTPException(
            status_code=404,
            detail="Tarea no encontrada"
        )

    return {
        "mensaje": "Tarea eliminada correctamente"
    }


# 11. CONECTAR EL FRONTEND
# Esta línea debe permanecer al final del archivo.
app.mount(
    "/",
    StaticFiles(directory="frontend", html=True),
    name="frontend"
)
