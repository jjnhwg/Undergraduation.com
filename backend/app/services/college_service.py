"""
College Service
"""
from typing import List, Optional, Dict, Any
from ..repositories.college_repository import CollegeRepository
from ..services.student_service import StudentService
from ..services.base_service import BaseService

class CollegeService(BaseService):
    """College business logic service"""
    
    def __init__(self, college_repository: CollegeRepository, student_service: StudentService):
        self.college_repository = college_repository
        self.student_service = student_service
    
    def get_by_id(self, id: str) -> Optional[Dict[str, Any]]:
        """Get college by ID (not used for colleges as they're subcollections)"""
        return None
    
    def get_all(self, filters: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
        """Get all colleges for a student"""
        return self.college_repository.get_all(filters)
    
    def create(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Create new college for a student"""
        college = self.college_repository.create(data)
        
        # Update student status based on college list
        if college and college.get('student_id'):
            self.student_service.update_status_from_colleges(college['student_id'])
        
        return college
    
    def update(self, id: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """Update college for a student"""
        college = self.college_repository.update(id, data)
        
        # Update student status based on college list
        if college and college.get('student_id'):
            self.student_service.update_status_from_colleges(college['student_id'])
        
        return college
    
    def delete(self, id: str) -> bool:
        """Delete college (not used directly)"""
        return False
    
    def delete_by_student_and_id(self, student_id: str, college_id: str) -> bool:
        """Delete college by student ID and college ID"""
        success = self.college_repository.delete_by_student_and_id(student_id, college_id)
        
        if success:
            # Update student status based on remaining college list
            self.student_service.update_status_from_colleges(student_id)
        
        return success
