"""
Note Service
"""
from typing import List, Optional, Dict, Any
from ..repositories.note_repository import NoteRepository
from ..services.base_service import BaseService

class NoteService(BaseService):
    """Note business logic service"""
    
    def __init__(self, note_repository: NoteRepository):
        self.note_repository = note_repository
    
    def get_by_id(self, id: str) -> Optional[Dict[str, Any]]:
        """Get note by ID"""
        return self.note_repository.get_by_id(id)
    
    def get_all(self, filters: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
        """Get all notes with optional filters"""
        return self.note_repository.get_all(filters)
    
    def create(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Create new note"""
        return self.note_repository.create(data)
    
    def update(self, id: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """Update note"""
        return self.note_repository.update(id, data)
    
    def delete(self, id: str) -> bool:
        """Delete note"""
        return self.note_repository.delete(id)
    
    def delete_by_student_and_id(self, student_id: str, note_id: str) -> bool:
        """Delete note by student ID and note ID"""
        return self.note_repository.delete_by_student_and_id(student_id, note_id)
