
from fastapi import FastAPI
from sqlalchemy import text
from app.database import engine

app = FastAPI(
    title="Self-Evolving Collaborative Multi-Agent AI System",
    description=(
        "Backend API for a collaborative multi-agent framework "
        "for software engineering and data intelligence."
    ),
    version="0.1.0",
)


@app.get("/")
def root():
    return {
        "message": "Self-Evolving Multi-Agent AI System API is running.",
        "status": "success",
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "backend",
    }
@app.get("/db-health")
def database_health():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status": "connected",
            "database": "self_evolving_ai",
        }

    except Exception:
        return {
            "status": "disconnected",
            "message": "Database connection failed.",
        }