
from fastapi import FastAPI

from app.database import engine, Base
from app import models
from app.routers import records, ai

# Create database tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI
app = FastAPI(
    title="Local AI CRUD API",
    description="A locally powered AI and CRUD application",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Local AI CRUD API is running!",
        "status": "success"
    }

# Register API routers
app.include_router(records.router)
app.include_router(ai.router)
