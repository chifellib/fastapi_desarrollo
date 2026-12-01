# Conexion a SQLite

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Ubicacion de la base de datos
DATABASE_URL = "sqlite:///./tasks.db"

# Crear el motor de conexion
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# Crear fabrica de sesiones
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Base para crear los modelos
Base = declarative_base()