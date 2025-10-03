"""
Student Repository
"""
import logging
from typing import List, Optional, Dict, Any
from datetime import datetime
from firebase_admin import firestore
from .base_repository import BaseRepository

logger = logging.getLogger(__name__)

class StudentRepository(BaseRepository):
    """Student data repository"""
    
    def __init__(self, db: firestore.Client):
        super().__init__(db, 'students')
    
    def get_by_id(self, id: str) -> Optional[Dict[str, Any]]:
        """Get student by ID"""
        try:
            doc = self.db.collection(self.collection_name).document(id).get()
            if not doc.exists:
                return None
            
            student_data = doc.to_dict()
            student_data['id'] = doc.id
            
            # Handle legacy field names
            if 'application_status' in student_data and 'status' not in student_data:
                student_data['status'] = student_data.pop('application_status')
            
            # Ensure required fields have defaults
            self._ensure_defaults(student_data)
            
            # Convert timestamps
            student_data = self.convert_timestamps_in_dict(student_data, 
                ['last_active', 'last_outbound_at', 'created_at', 'updated_at'])
            
            return student_data
        except Exception as e:
            logger.error(f"Error getting student {id}: {e}")
            return None
    
    def get_all(self, filters: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
        """Get all students with optional filters"""
        try:
            students_ref = self.db.collection(self.collection_name)
            
            # Apply filters
            if filters and 'status' in filters:
                students_ref = students_ref.where('status', '==', filters['status'])
            
            docs = students_ref.stream()
            students = []
            
            for doc in docs:
                student_data = doc.to_dict()
                student_data['id'] = doc.id
                
                # Handle legacy field names
                if 'application_status' in student_data and 'status' not in student_data:
                    student_data['status'] = student_data.pop('application_status')
                
                # Ensure required fields have defaults
                self._ensure_defaults(student_data)
                
                # Convert timestamps
                student_data = self.convert_timestamps_in_dict(student_data, 
                    ['last_active', 'last_outbound_at', 'created_at', 'updated_at'])
                
                # Apply search filter if provided
                if filters and 'search' in filters:
                    search_lower = filters['search'].lower()
                    if (search_lower not in student_data.get('name', '').lower() and 
                        search_lower not in student_data.get('email', '').lower()):
                        continue
                
                students.append(student_data)
            
            return students
        except Exception as e:
            logger.error(f"Error getting students: {e}")
            return []
    
    def create(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Create new student"""
        try:
            data['created_at'] = datetime.now()
            data['updated_at'] = datetime.now()
            
            doc_ref = self.db.collection(self.collection_name).add(data)
            student_id = doc_ref[1].id
            
            # Get the created student
            return self.get_by_id(student_id)
        except Exception as e:
            logger.error(f"Error creating student: {e}")
            raise
    
    def update(self, id: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """Update student"""
        try:
            doc_ref = self.db.collection(self.collection_name).document(id)
            doc = doc_ref.get()
            
            if not doc.exists:
                return None
            
            update_data = {k: v for k, v in data.items() if v is not None}
            update_data['updated_at'] = datetime.now()
            
            doc_ref.update(update_data)
            
            return self.get_by_id(id)
        except Exception as e:
            logger.error(f"Error updating student {id}: {e}")
            raise
    
    def delete(self, id: str) -> bool:
        """Delete student"""
        try:
            self.db.collection(self.collection_name).document(id).delete()
            return True
        except Exception as e:
            logger.error(f"Error deleting student {id}: {e}")
            return False
    
    def _ensure_defaults(self, student_data: Dict[str, Any]) -> None:
        """Ensure required fields have defaults"""
        defaults = {
            'tags': [],
            'phone': None,
            'country': None,
            'grade': None,
            'notes': None,
            'gpa': None,
            'school_year': None,
            'preferred_majors': [],
            'preferred_states': [],
            'class_size_preference': None,
            'tuition_budget': None,
            'act_score': None,
            'sat_score': None,
            'sat_english': None,
            'sat_math': None,
        }
        
        for key, default_value in defaults.items():
            if key not in student_data:
                student_data[key] = default_value
