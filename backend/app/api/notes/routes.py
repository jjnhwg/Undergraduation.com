"""
Note API Routes
"""
from fastapi import APIRouter, HTTPException, Depends
from typing import List
from ...core.container import container
from ...services.note_service import NoteService
from ...models import Note, NoteCreate

router = APIRouter()

def get_note_service() -> NoteService:
    """Dependency injection for note service"""
    return container.note_service()

@router.get("/students/{student_id}/notes", response_model=List[Note])
async def get_student_notes(
    student_id: str,
    note_service: NoteService = Depends(get_note_service)
):
    """Get all notes for a specific student"""
    try:
        notes = note_service.get_all({'student_id': student_id})
        return [Note(**note) for note in notes]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/students/{student_id}/notes", response_model=Note)
async def create_student_note(
    student_id: str,
    note: NoteCreate,
    note_service: NoteService = Depends(get_note_service)
):
    """Create a new note for a student"""
    try:
        note_data = note.model_dump()
        note_data['student_id'] = student_id
        created_note = note_service.create(note_data)
        return Note(**created_note)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.put("/students/{student_id}/notes/{note_id}", response_model=Note)
async def update_student_note(
    student_id: str,
    note_id: str,
    note: NoteCreate,
    note_service: NoteService = Depends(get_note_service)
):
    """Update a note for a student"""
    try:
        note_data = note.model_dump()
        note_data['student_id'] = student_id
        updated_note = note_service.update(note_id, note_data)
        return Note(**updated_note)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.delete("/students/{student_id}/notes/{note_id}")
async def delete_student_note(
    student_id: str,
    note_id: str,
    note_service: NoteService = Depends(get_note_service)
):
    """Delete a note for a student"""
    try:
        success = note_service.delete_by_student_and_id(student_id, note_id)
        if not success:
            raise HTTPException(status_code=404, detail="Note not found")
        return {"message": "Note deleted successfully"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
