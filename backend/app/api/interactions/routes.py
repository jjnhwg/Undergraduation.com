"""
Interaction API Routes
"""
from fastapi import APIRouter, HTTPException, Depends, Query
from typing import List, Optional
from ...core.container import container
from ...services.interaction_service import InteractionService
from ...models import Interaction, InteractionCreate

router = APIRouter()

def get_interaction_service() -> InteractionService:
    """Dependency injection for interaction service"""
    return container.get(InteractionService)

@router.get("/students/{student_id}/interactions", response_model=List[Interaction])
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

@router.post("/students/{student_id}/interactions", response_model=Interaction)
async def create_student_interaction(
    student_id: str,
    interaction: InteractionCreate,
    interaction_service: InteractionService = Depends(get_interaction_service)
):
    """Create a new interaction for a student"""
    try:
        interaction_data = interaction.model_dump()
        interaction_data['student_id'] = student_id
        created_interaction = interaction_service.create(interaction_data)
        return Interaction(**created_interaction)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("", response_model=List[Interaction])
async def get_all_interactions(
    student_id: Optional[str] = Query(None, description="Filter by student ID"),
    interaction_type: Optional[str] = Query(None, description="Filter by interaction type"),
    days_back: Optional[int] = Query(None, description="Filter by days back"),
    interaction_service: InteractionService = Depends(get_interaction_service)
):
    """Get all interactions with optional filters"""
    try:
        filters = {}
        if student_id:
            filters['student_id'] = student_id
        if interaction_type:
            filters['type'] = interaction_type
        if days_back:
            filters['days_back'] = days_back
        
        interactions = interaction_service.get_all(filters)
        return [Interaction(**interaction) for interaction in interactions]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
