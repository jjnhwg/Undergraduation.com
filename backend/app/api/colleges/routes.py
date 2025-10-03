"""
College API Routes
"""
from fastapi import APIRouter, HTTPException, Depends
from typing import List
from ...core.container import container
from ...services.college_service import CollegeService
from ...models import College, CollegeCreate, CollegeUpdate

router = APIRouter()

def get_college_service() -> CollegeService:
    """Dependency injection for college service"""
    return container.get(CollegeService)

@router.get("/students/{student_id}/colleges", response_model=List[College])
async def get_student_colleges(
    student_id: str,
    college_service: CollegeService = Depends(get_college_service)
):
    """Get all colleges for a specific student"""
    try:
        colleges = college_service.get_all({'student_id': student_id})
        return [College(**college) for college in colleges]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/students/{student_id}/colleges", response_model=College)
async def create_student_college(
    student_id: str,
    college: CollegeCreate,
    college_service: CollegeService = Depends(get_college_service)
):
    """Create a new college for a student"""
    try:
        college_data = college.model_dump()
        college_data['student_id'] = student_id
        created_college = college_service.create(college_data)
        return College(**created_college)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.put("/students/{student_id}/colleges/{college_id}", response_model=College)
async def update_student_college(
    student_id: str,
    college_id: str,
    college: CollegeUpdate,
    college_service: CollegeService = Depends(get_college_service)
):
    """Update a college for a student"""
    try:
        update_data = {k: v for k, v in college.model_dump(exclude_unset=True).items() if v is not None}
        update_data['student_id'] = student_id
        updated_college = college_service.update(college_id, update_data)
        
        if not updated_college:
            raise HTTPException(status_code=404, detail="College not found")
        
        return College(**updated_college)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.delete("/students/{student_id}/colleges/{college_id}")
async def delete_student_college(
    student_id: str,
    college_id: str,
    college_service: CollegeService = Depends(get_college_service)
):
    """Delete a college for a student"""
    try:
        success = college_service.delete_by_student_and_id(student_id, college_id)
        if not success:
            raise HTTPException(status_code=404, detail="College not found")
        
        return {"message": "College deleted successfully"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
