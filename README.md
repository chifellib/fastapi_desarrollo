
# ToDoAPP - Gestor de Tareas

## Descripción del proyecto

ToDoAPP es una aplicación web desarrollada con Python y FastAPI que permite gestionar tareas de manera sencilla y organizada.

El sistema permite crear, consultar, actualizar, completar y eliminar tareas. Cuenta con una interfaz web que se comunica con una API REST y utiliza una base de datos SQLite para almacenar la información.

## Tecnologías utilizadas

### Backend
- Python
- FastAPI
- SQLAlchemy
- Pydantic
- SQLite
- Uvicorn

### Frontend
- HTML5
- CSS3
- JavaScript

### Control de versiones
- Git
- GitHub

## Funcionalidades

- Crear nuevas tareas.
- Consultar todas las tareas registradas.
- Consultar una tarea por su identificador.
- Editar la información de las tareas.
- Marcar tareas como completadas.
- Reabrir tareas completadas.
- Eliminar tareas.
- Almacenar la información utilizando SQLite.

## Estructura del proyecto

```text
ToDoAPP/
│
├── frontend/
│   └── index.html
│
├── .gitignore
├── main.py
├── database.py
├── models.py
├── schemas.py
├── crud.py
├── requirements.txt
└── README.md
```

## Requisitos previos

Para ejecutar el proyecto necesitas tener instalado:

- Python 3.10 o superior.
- Visual Studio Code (recomendado).
- Git (opcional, para control de versiones).

## Instalación y ejecución

### 1. Clonar el repositorio

```bash
git clone https://github.com/chifellib/fastapi_desarrollo.git
```

### 2. Entrar a la carpeta

```bash
cd fastapi_desarrollo
```

### 3. Crear el entorno virtual

```bash
python -m venv .venv
```

### 4. Activar el entorno virtual

En Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Instalar las dependencias

```bash
pip install -r requirements.txt
```

### 6. Ejecutar el servidor

```bash
uvicorn main:app --reload
```

### 7. Abrir la aplicación

Interfaz web:

http://127.0.0.1:8000

Documentación de la API:

http://127.0.0.1:8000/docs

## Base de datos

El proyecto utiliza SQLite mediante SQLAlchemy.

La base de datos se crea automáticamente al ejecutar la aplicación, utilizando el archivo:

```text
tasks.db
```

## Endpoints de la API

| Método | Endpoint | Descripción |
|---|---|---|
| POST | /tasks | Crear una tarea |
| GET | /tasks | Consultar todas las tareas |
| GET | /tasks/{task_id} | Consultar una tarea |
| PUT | /tasks/{task_id} | Actualizar una tarea |
| DELETE | /tasks/{task_id} | Eliminar una tarea |

## Autor

**Juan Felipe Ibarra Manosalva**

Proyecto académico desarrollado como parte de la formación en Ingeniería en Sistemas.

## Repositorio

GitHub: https://github.com/chifellib/fastapi_desarrollo
