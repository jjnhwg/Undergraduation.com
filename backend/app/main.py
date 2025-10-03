"""
Refactored Main Application
"""
import os
from dotenv import load_dotenv
from fastapi import FastAPI

# Load environment variables
load_dotenv()
from fastapi.middleware.cors import CORSMiddleware
from firebase_config import db
from .core.dependencies import setup_dependencies
from .api.students.routes import router as students_router
from .api.colleges.routes import router as colleges_router
from .api.users.routes import router as users_router
from .api.interactions.routes import router as interactions_router
from .api.communications.routes import router as communications_router
from .api.notes.routes import router as notes_router
from .api.tasks.routes import router as tasks_router

# Setup dependency injection
setup_dependencies(db)

app = FastAPI(title="Undergraduation CRM API", version="3.0.0")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React app URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(students_router, prefix="/students", tags=["students"])
app.include_router(colleges_router, prefix="", tags=["colleges"])
app.include_router(users_router, prefix="/users", tags=["users"])
app.include_router(interactions_router, prefix="/interactions", tags=["interactions"])
app.include_router(communications_router, prefix="", tags=["communications"])
app.include_router(notes_router, prefix="", tags=["notes"])
app.include_router(tasks_router, prefix="/tasks", tags=["tasks"])

@app.get("/")
async def root():
    return {"message": "Undergraduation CRM API v3.0 - Refactored with Dependency Injection"}

# Health check endpoint
@app.get("/health")
async def health_check():
    return {"status": "healthy", "version": "3.0.0"}
