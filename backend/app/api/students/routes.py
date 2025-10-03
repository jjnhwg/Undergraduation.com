"""
Student API Routes
"""
import logging
from fastapi import APIRouter, HTTPException, Query, Depends
from typing import List, Optional
from ...core.container import container
from ...services.student_service import StudentService
from ...models import Student, StudentCreate, StudentUpdate, Interaction
from ...services.interaction_service import InteractionService

logger = logging.getLogger(__name__)

router = APIRouter()

def get_student_service() -> StudentService:
    """Dependency injection for student service"""
    return container.get(StudentService)

def get_interaction_service() -> InteractionService:
    """Dependency injection for interaction service"""
    return container.get(InteractionService)

@router.get("/", response_model=List[Student])
async def get_students(
    search: Optional[str] = Query(None, description="Search by name or email"),
    status: Optional[str] = Query(None, description="Filter by application status"),
    student_service: StudentService = Depends(get_student_service)
):
    """Get all students with optional filtering"""
    try:
        filters = {}
        if search:
            filters['search'] = search
        if status:
            filters['status'] = status
        
        students = student_service.get_all(filters)
        return [Student(**student) for student in students]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{student_id}", response_model=Student)
async def get_student(
    student_id: str,
    student_service: StudentService = Depends(get_student_service)
):
    """Get a specific student by ID"""
    try:
        student = student_service.get_by_id(student_id)
        if not student:
            raise HTTPException(status_code=404, detail="Student not found")
        
        return Student(**student)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/", response_model=Student)
async def create_student(
    student: StudentCreate,
    student_service: StudentService = Depends(get_student_service)
):
    """Create a new student"""
    try:
        student_data = student.model_dump()
        created_student = student_service.create(student_data)
        return Student(**created_student)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.put("/{student_id}", response_model=Student)
async def update_student(
    student_id: str,
    student: StudentUpdate,
    student_service: StudentService = Depends(get_student_service)
):
    """Update a student"""
    try:
        update_data = {k: v for k, v in student.model_dump().items() if v is not None}
        updated_student = student_service.update(student_id, update_data)
        
        if not updated_student:
            raise HTTPException(status_code=404, detail="Student not found")
        
        return Student(**updated_student)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/{student_id}/regenerate-summary", response_model=Student)
async def regenerate_ai_summary(
    student_id: str,
    student_service: StudentService = Depends(get_student_service)
):
    """Regenerate AI summary for a student"""
    try:
        updated_student = student_service.regenerate_ai_summary(student_id)
        if not updated_student:
            raise HTTPException(status_code=404, detail="Student not found")
        
        return Student(**updated_student)
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Unexpected error in regenerate_ai_summary: {e}")
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")

@router.get("/{student_id}/interactions", response_model=List[Interaction])
async def get_student_interactions(
    student_id: str,
    interaction_service: InteractionService = Depends(get_interaction_service)
):
    """Get all interactions for a specific student"""
    try:
        interactions = interaction_service.get_all({'student_id': student_id})
        return [Interaction(**interaction) for interaction in interactions]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
