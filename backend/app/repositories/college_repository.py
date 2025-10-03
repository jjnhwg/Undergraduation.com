"""
College Repository
"""
import logging
from typing import List, Optional, Dict, Any
from datetime import datetime
from firebase_admin import firestore
from .base_repository import BaseRepository

logger = logging.getLogger(__name__)

class CollegeRepository(BaseRepository):
    """College data repository"""
    
    def __init__(self, db: firestore.Client):
        super().__init__(db, 'colleges')
    
    def get_by_id(self, id: str) -> Optional[Dict[str, Any]]:
        """Get college by ID (not used for colleges as they're subcollections)"""
        return None
    
    def get_all(self, filters: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
        """Get all colleges for a student"""
        try:
            if not filters or 'student_id' not in filters:
                return []
            
            student_id = filters['student_id']
            docs = self.db.collection('students').document(student_id).collection('colleges').stream()
            colleges = []
            
            for doc in docs:
                college_data = doc.to_dict()
                college_data['id'] = doc.id
                college_data['student_id'] = student_id
                
                # Convert timestamps
                college_data = self.convert_timestamps_in_dict(college_data, 
                    ['application_deadline', 'created_at', 'updated_at'])
                
                colleges.append(college_data)
            
            return colleges
        except Exception as e:
            logger.error(f"Error getting colleges: {e}")
            return []
    
    def create(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Create new college for a student"""
        try:
            student_id = data.get('student_id')
            if not student_id:
                raise ValueError("student_id is required")
            
            college_data = data.copy()
            college_data['created_at'] = datetime.now()
            college_data['updated_at'] = datetime.now()
            
            doc_ref = self.db.collection('students').document(student_id).collection('colleges').add(college_data)
            college_id = doc_ref[1].id
            
            # Get the created college
            doc = self.db.collection('students').document(student_id).collection('colleges').document(college_id).get()
            college_data = doc.to_dict()
            college_data['id'] = doc.id
            college_data['student_id'] = student_id
            
            # Convert timestamps
            college_data = self.convert_timestamps_in_dict(college_data, 
                ['application_deadline', 'created_at', 'updated_at'])
            
            return college_data
        except Exception as e:
            logger.error(f"Error creating college: {e}")
            raise
    
    def update(self, id: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """Update college for a student"""
        try:
            student_id = data.get('student_id')
            if not student_id:
                raise ValueError("student_id is required")
            
            college_data = {k: v for k, v in data.items() if v is not None and k != 'student_id'}
            college_data['updated_at'] = datetime.now()
            
            doc_ref = self.db.collection('students').document(student_id).collection('colleges').document(id)
            doc_ref.update(college_data)
            
            # Get the updated college
            doc = doc_ref.get()
            college_data = doc.to_dict()
            college_data['id'] = doc.id
            college_data['student_id'] = student_id
            
            # Convert timestamps
            college_data = self.convert_timestamps_in_dict(college_data, 
                ['application_deadline', 'created_at', 'updated_at'])
            
            return college_data
        except Exception as e:
            logger.error(f"Error updating college {id}: {e}")
            raise
    
    def delete(self, id: str) -> bool:
        """Delete college for a student"""
        try:
            # Note: This method needs student_id to be passed in filters
            return False  # This should be handled by the service layer
        except Exception as e:
            logger.error(f"Error deleting college {id}: {e}")
            return False
    
    def delete_by_student_and_id(self, student_id: str, college_id: str) -> bool:
        """Delete college by student ID and college ID"""
        try:
            self.db.collection('students').document(student_id).collection('colleges').document(college_id).delete()
            return True
        except Exception as e:
            logger.error(f"Error deleting college {college_id} for student {student_id}: {e}")
            return False
