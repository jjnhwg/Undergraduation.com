"""
Communication Repository
"""
import logging
from typing import List, Optional, Dict, Any
from datetime import datetime
from firebase_admin import firestore
from .base_repository import BaseRepository

logger = logging.getLogger(__name__)

class CommunicationRepository(BaseRepository):
    """Communication data repository"""
    
    def __init__(self, db: firestore.Client):
        super().__init__(db, 'communications')
    
    def get_by_id(self, id: str) -> Optional[Dict[str, Any]]:
        """Get communication by ID"""
        try:
            # Communications are stored as subcollections under students
            # This method would need to search across all students
            return None  # Not implemented for subcollections
        except Exception as e:
            logger.error(f"Error getting communication {id}: {e}")
            return None
    
    def get_all(self, filters: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
        """Get all communications with optional filters"""
        try:
            communications = []
            print(f"DEBUG: get_all called with filters: {filters}")
            
            if filters and 'student_id' in filters:
                # Get communications for specific student
                student_id = filters['student_id']
                print(f"DEBUG: Getting communications for student_id: {student_id}")
                docs = self.db.collection('students').document(student_id).collection('communications').stream()
                
                doc_count = 0
                for doc in docs:
                    doc_count += 1
                    communication_data = doc.to_dict()
                    communication_data['id'] = doc.id
                    communication_data['student_id'] = student_id
                    
                    # Convert timestamps
                    communication_data = self.convert_timestamps_in_dict(communication_data, 
                        ['timestamp', 'created_at'])
                    
                    communications.append(communication_data)
                    print(f"DEBUG: Added communication {doc_count}: {communication_data.get('subject', 'No subject')}")
                
                print(f"DEBUG: Found {doc_count} communications for student {student_id}")
            else:
                print("DEBUG: No student_id filter, getting all communications")
                # Get all communications across all students (if no student_id filter)
                students_docs = self.db.collection('students').stream()
                
                for student_doc in students_docs:
                    student_id = student_doc.id
                    docs = self.db.collection('students').document(student_id).collection('communications').stream()
                    
                    for doc in docs:
                        communication_data = doc.to_dict()
                        communication_data['id'] = doc.id
                        communication_data['student_id'] = student_id
                        
                        # Convert timestamps
                        communication_data = self.convert_timestamps_in_dict(communication_data, 
                            ['timestamp', 'created_at'])
                        
                        communications.append(communication_data)
            
            # Sort by timestamp descending
            def get_sort_key(comm):
                timestamp = comm.get('timestamp')
                if timestamp is None:
                    return datetime.min
                # Handle timezone-aware timestamps by making them timezone-naive
                if hasattr(timestamp, 'replace') and timestamp.tzinfo is not None:
                    return timestamp.replace(tzinfo=None)
                return timestamp
            
            communications.sort(key=get_sort_key, reverse=True)
            print(f"DEBUG: Returning {len(communications)} communications")
            return communications
        except Exception as e:
            print(f"DEBUG: Exception in get_all: {e}")
            logger.error(f"Error getting communications: {e}")
            return []
    
    def create(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Create new communication"""
        try:
            student_id = data.get('student_id')
            if not student_id:
                raise ValueError("student_id is required")
            
            communication_data = data.copy()
            communication_data['created_at'] = datetime.now()
            
            doc_ref = self.db.collection('students').document(student_id).collection('communications').add(communication_data)
            communication_id = doc_ref[1].id
            
            # Get the created communication
            doc = self.db.collection('students').document(student_id).collection('communications').document(communication_id).get()
            communication_data = doc.to_dict()
            communication_data['id'] = doc.id
            communication_data['student_id'] = student_id
            
            # Convert timestamps
            communication_data = self.convert_timestamps_in_dict(communication_data, 
                ['timestamp', 'created_at'])
            
            return communication_data
        except Exception as e:
            logger.error(f"Error creating communication: {e}")
            raise
    
    def update(self, id: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """Update communication"""
        try:
            student_id = data.get('student_id')
            if not student_id:
                raise ValueError("student_id is required")
            
            communication_data = {k: v for k, v in data.items() if v is not None and k != 'student_id'}
            
            doc_ref = self.db.collection('students').document(student_id).collection('communications').document(id)
            doc_ref.update(communication_data)
            
            # Get the updated communication
            doc = doc_ref.get()
            communication_data = doc.to_dict()
            communication_data['id'] = doc.id
            communication_data['student_id'] = student_id
            
            # Convert timestamps
            communication_data = self.convert_timestamps_in_dict(communication_data, 
                ['timestamp', 'created_at'])
            
            return communication_data
        except Exception as e:
            logger.error(f"Error updating communication {id}: {e}")
            raise
    
    def delete(self, id: str) -> bool:
        """Delete communication"""
        try:
            # This method needs student_id to be passed in filters
            return False  # This should be handled by the service layer
        except Exception as e:
            logger.error(f"Error deleting communication {id}: {e}")
            return False
