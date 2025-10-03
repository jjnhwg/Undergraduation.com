"""
Student Service
"""
import logging
from typing import List, Optional, Dict, Any
from datetime import datetime
from ..repositories.student_repository import StudentRepository
from ..repositories.college_repository import CollegeRepository
from ..services.base_service import BaseService
from ..utils.ai_summary_generator import generate_ai_summary

logger = logging.getLogger(__name__)

class StudentService(BaseService):
    """Student business logic service"""
    
    def __init__(self, student_repository: StudentRepository, college_repository: CollegeRepository):
        self.student_repository = student_repository
        self.college_repository = college_repository
    
    def get_by_id(self, id: str) -> Optional[Dict[str, Any]]:
        """Get student by ID"""
        student = self.student_repository.get_by_id(id)
        if student:
            # Generate AI summary if not exists
            if not student.get('ai_summary'):
                try:
                    student['ai_summary'] = generate_ai_summary(student)
                    # Update the student record with the generated summary
                    self.student_repository.update(id, {
                        'ai_summary': student['ai_summary'],
                        'updated_at': datetime.now()
                    })
                except Exception as e:
                    logger.error(f"Error generating AI summary for student {id}: {e}")
                    student['ai_summary'] = "AI summary generation failed. Please try again later."
        return student
    
    def get_all(self, filters: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
        """Get all students with optional filters"""
        students = self.student_repository.get_all(filters)
        
        # Generate AI summaries for students that don't have them
        for student in students:
            if not student.get('ai_summary'):
                try:
                    student['ai_summary'] = generate_ai_summary(student)
                    # Update the student record with the generated summary
                    self.student_repository.update(student['id'], {
                        'ai_summary': student['ai_summary'],
                        'updated_at': datetime.now()
                    })
                except Exception as e:
                    logger.error(f"Error generating AI summary for student {student['id']}: {e}")
                    student['ai_summary'] = "AI summary generation failed. Please try again later."
        
        return students
    
    def create(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Create new student"""
        return self.student_repository.create(data)
    
    def update(self, id: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """Update student"""
        return self.student_repository.update(id, data)
    
    def delete(self, id: str) -> bool:
        """Delete student"""
        return self.student_repository.delete(id)
    
    def regenerate_ai_summary(self, id: str) -> Optional[Dict[str, Any]]:
        """Regenerate AI summary for a student"""
        student = self.student_repository.get_by_id(id)
        if not student:
            return None
        
        try:
            new_summary = generate_ai_summary(student)
        except Exception as e:
            logger.error(f"Error generating AI summary for student {id}: {e}")
            new_summary = f"AI summary generation failed: {str(e)}"
        
        # Update the student record
        updated_student = self.student_repository.update(id, {
            'ai_summary': new_summary,
            'updated_at': datetime.now()
        })
        
        return updated_student
    
    def calculate_status_from_colleges(self, student_id: str) -> str:
        """Calculate student status based on their college list"""
        try:
            colleges = self.college_repository.get_all({'student_id': student_id})
            
            if not colleges:
                return "Exploring"
            
            college_statuses = [college.get('status', 'interested') for college in colleges]
            
            # If all colleges are applied or higher, student is submitted
            if all(status in ['applied', 'accepted', 'rejected', 'waitlisted'] for status in college_statuses):
                return "Submitted"
            
            # If any college is in applying stage, student is applying
            if any(status == 'applying' for status in college_statuses):
                return "Applying"
            
            # If any college is in shortlisting stage, student is shortlisting
            if any(status == 'shortlisting' for status in college_statuses):
                return "Shortlisting"
            
            # If all colleges are just interested, student is exploring
            if all(status == 'interested' for status in college_statuses):
                return "Exploring"
            
            # Default fallback
            return "Exploring"
            
        except Exception as e:
            logger.error(f"Error calculating student status for {student_id}: {e}")
            return "Exploring"
    
    def update_status_from_colleges(self, student_id: str) -> Optional[Dict[str, Any]]:
        """Update student status based on college list"""
        new_status = self.calculate_status_from_colleges(student_id)
        return self.student_repository.update(student_id, {
            'status': new_status,
            'updated_at': datetime.now()
        })
