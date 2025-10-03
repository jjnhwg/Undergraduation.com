"""
Communication API Routes
"""
from fastapi import APIRouter, HTTPException, Depends
from typing import List
from ...core.container import container
from ...services.communication_service import CommunicationService
from ...models import Communication, CommunicationCreate

router = APIRouter()

def get_communication_service() -> CommunicationService:
    """Dependency injection for communication service"""
    return container.get(CommunicationService)

@router.get("/students/{student_id}/communications", response_model=List[Communication])
async def get_student_communications(
    student_id: str,
    communication_service: CommunicationService = Depends(get_communication_service)
):
    """Get all communications for a specific student"""
    try:
        print(f"DEBUG API: Getting communications for student_id: {student_id}")
        communications = communication_service.get_all({'student_id': student_id})
        print(f"DEBUG API: Service returned {len(communications)} communications")
        return [Communication(**communication) for communication in communications]
    except Exception as e:
        print(f"DEBUG API: Exception: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/students/{student_id}/communications", response_model=Communication)
async def create_student_communication(
    student_id: str,
    communication: CommunicationCreate,
    communication_service: CommunicationService = Depends(get_communication_service)
):
    """Create a new communication for a student"""
    try:
        from datetime import datetime
        communication_data = communication.model_dump()
        communication_data['student_id'] = student_id
        communication_data['timestamp'] = datetime.now()
        created_communication = communication_service.create(communication_data)
        return Communication(**created_communication)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
