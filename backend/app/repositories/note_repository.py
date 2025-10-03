"""
Note Repository
"""
import logging
from typing import List, Optional, Dict, Any
from datetime import datetime
from firebase_admin import firestore
from .base_repository import BaseRepository

logger = logging.getLogger(__name__)

class NoteRepository(BaseRepository):
    """Note data repository"""
    
    def __init__(self, db: firestore.Client):
        super().__init__(db, 'notes')
    
    def get_by_id(self, id: str) -> Optional[Dict[str, Any]]:
        """Get note by ID"""
        try:
            # Notes are stored as subcollections under students
            # This method would need to search across all students
            return None  # Not implemented for subcollections
        except Exception as e:
            logger.error(f"Error getting note {id}: {e}")
            return None
    
    def get_all(self, filters: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
        """Get all notes with optional filters"""
        try:
            notes = []
            
            if filters and 'student_id' in filters:
                # Get notes for specific student
                student_id = filters['student_id']
                logger.info(f"Getting notes for student: {student_id}")
                
                try:
                    docs = self.db.collection('students').document(student_id).collection('notes').stream()
                    
                    for doc in docs:
                        logger.info(f"Found note: {doc.id}")
                        note_data = doc.to_dict()
                        note_data['id'] = doc.id
                        note_data['student_id'] = student_id
                        
                        # Convert timestamps
                        try:
                            note_data = self.convert_timestamps_in_dict(note_data, 
                                ['timestamp', 'created_at', 'updated_at'])
                        except Exception as e:
                            logger.error(f"Error converting timestamps: {e}")
                            # Continue without timestamp conversion
                        
                        notes.append(note_data)
                except Exception as e:
                    logger.error(f"Error querying notes: {e}")
                    return []
            
            # Sort by timestamp descending
            notes.sort(key=lambda x: x.get('timestamp', datetime.min), reverse=True)
            
            return notes
        except Exception as e:
            logger.error(f"Error getting notes: {e}")
            return []
    
    def create(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Create new note"""
        try:
            student_id = data.get('student_id')
            if not student_id:
                raise ValueError("student_id is required")
            
            note_data = data.copy()
            note_data['timestamp'] = datetime.now()
            note_data['created_at'] = datetime.now()
            note_data['updated_at'] = datetime.now()
            
            doc_ref = self.db.collection('students').document(student_id).collection('notes').add(note_data)
            note_id = doc_ref[1].id
            
            # Get the created note
            doc = self.db.collection('students').document(student_id).collection('notes').document(note_id).get()
            note_data = doc.to_dict()
            note_data['id'] = doc.id
            note_data['student_id'] = student_id
            
            # Convert timestamps
            note_data = self.convert_timestamps_in_dict(note_data, 
                ['timestamp', 'created_at', 'updated_at'])
            
            return note_data
        except Exception as e:
            logger.error(f"Error creating note: {e}")
            raise
    
    def update(self, id: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """Update note"""
        try:
            student_id = data.get('student_id')
            if not student_id:
                raise ValueError("student_id is required")
            
            note_data = {k: v for k, v in data.items() if v is not None and k != 'student_id'}
            note_data['updated_at'] = datetime.now()
            
            doc_ref = self.db.collection('students').document(student_id).collection('notes').document(id)
            doc_ref.update(note_data)
            
            # Get the updated note
            doc = doc_ref.get()
            note_data = doc.to_dict()
            note_data['id'] = doc.id
            note_data['student_id'] = student_id
            
            # Convert timestamps
            note_data = self.convert_timestamps_in_dict(note_data, 
                ['timestamp', 'created_at', 'updated_at'])
            
            return note_data
        except Exception as e:
            logger.error(f"Error updating note {id}: {e}")
            raise
    
    def delete(self, id: str) -> bool:
        """Delete note"""
        try:
            # This method needs student_id to be passed in filters
            return False  # This should be handled by the service layer
        except Exception as e:
            logger.error(f"Error deleting note {id}: {e}")
            return False
    
    def delete_by_student_and_id(self, student_id: str, note_id: str) -> bool:
        """Delete note by student ID and note ID"""
        try:
            self.db.collection('students').document(student_id).collection('notes').document(note_id).delete()
            return True
        except Exception as e:
            logger.error(f"Error deleting note {note_id} for student {student_id}: {e}")
            return False
