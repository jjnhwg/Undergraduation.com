"""
Interaction Repository
"""
import logging
from typing import List, Optional, Dict, Any
from datetime import datetime, timedelta
from firebase_admin import firestore
from .base_repository import BaseRepository

logger = logging.getLogger(__name__)

class InteractionRepository(BaseRepository):
    """Interaction data repository"""
    
    def __init__(self, db: firestore.Client):
        super().__init__(db, 'interactions')
    
    def get_by_id(self, id: str) -> Optional[Dict[str, Any]]:
        """Get interaction by ID"""
        try:
            # Interactions are stored as subcollections under students
            # This method would need to search across all students
            return None  # Not implemented for subcollections
        except Exception as e:
            logger.error(f"Error getting interaction {id}: {e}")
            return None
    
    def get_all(self, filters: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
        """Get all interactions with optional filters"""
        try:
            interactions = []
            
            if filters and 'student_id' in filters:
                # Get interactions for specific student
                student_id = filters['student_id']
                docs = self.db.collection('students').document(student_id).collection('interactions').stream()
                
                for doc in docs:
                    interaction_data = doc.to_dict()
                    interaction_data['id'] = doc.id
                    interaction_data['student_id'] = student_id
                    
                    # Convert timestamps
                    interaction_data = self.convert_timestamps_in_dict(interaction_data, 
                        ['timestamp', 'created_at'])
                    
                    # Apply additional filters
                    if filters.get('type') and interaction_data.get('type') != filters['type']:
                        continue
                    
                    if filters.get('days_back'):
                        days_back = filters['days_back']
                        cutoff_date = datetime.now() - timedelta(days=days_back)
                        interaction_timestamp = interaction_data.get('timestamp')
                        if interaction_timestamp:
                            # Handle timezone-aware timestamps
                            if hasattr(interaction_timestamp, 'replace'):
                                # Make timezone-aware timestamp timezone-naive for comparison
                                interaction_timestamp = interaction_timestamp.replace(tzinfo=None)
                            if interaction_timestamp < cutoff_date:
                                continue
                    
                    interactions.append(interaction_data)
            else:
                # Get all interactions across all students
                students_docs = self.db.collection('students').stream()
                
                for student_doc in students_docs:
                    student_id = student_doc.id
                    interaction_docs = self.db.collection('students').document(student_id).collection('interactions').stream()
                    
                    for doc in interaction_docs:
                        interaction_data = doc.to_dict()
                        interaction_data['id'] = doc.id
                        interaction_data['student_id'] = student_id
                        
                        # Convert timestamps
                        interaction_data = self.convert_timestamps_in_dict(interaction_data, 
                            ['timestamp', 'created_at'])
                        
                        # Apply filters
                        if filters and filters.get('type') and interaction_data.get('type') != filters['type']:
                            continue
                        
                        if filters and filters.get('days_back'):
                            days_back = filters['days_back']
                            cutoff_date = datetime.now() - timedelta(days=days_back)
                            interaction_timestamp = interaction_data.get('timestamp')
                            if interaction_timestamp:
                                # Handle timezone-aware timestamps
                                if hasattr(interaction_timestamp, 'replace'):
                                    # Make timezone-aware timestamp timezone-naive for comparison
                                    interaction_timestamp = interaction_timestamp.replace(tzinfo=None)
                                if interaction_timestamp < cutoff_date:
                                    continue
                        
                        interactions.append(interaction_data)
            
            # Sort by timestamp descending
            interactions.sort(key=lambda x: x.get('timestamp', datetime.min), reverse=True)
            
            return interactions
        except Exception as e:
            logger.error(f"Error getting interactions: {e}")
            return []
    
    def create(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Create new interaction"""
        try:
            student_id = data.get('student_id')
            if not student_id:
                raise ValueError("student_id is required")
            
            interaction_data = data.copy()
            interaction_data['created_at'] = datetime.now()
            
            doc_ref = self.db.collection('students').document(student_id).collection('interactions').add(interaction_data)
            interaction_id = doc_ref[1].id
            
            # Get the created interaction
            doc = self.db.collection('students').document(student_id).collection('interactions').document(interaction_id).get()
            interaction_data = doc.to_dict()
            interaction_data['id'] = doc.id
            interaction_data['student_id'] = student_id
            
            # Convert timestamps
            interaction_data = self.convert_timestamps_in_dict(interaction_data, 
                ['timestamp', 'created_at'])
            
            return interaction_data
        except Exception as e:
            logger.error(f"Error creating interaction: {e}")
            raise
    
    def update(self, id: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """Update interaction"""
        try:
            student_id = data.get('student_id')
            if not student_id:
                raise ValueError("student_id is required")
            
            interaction_data = {k: v for k, v in data.items() if v is not None and k != 'student_id'}
            
            doc_ref = self.db.collection('students').document(student_id).collection('interactions').document(id)
            doc_ref.update(interaction_data)
            
            # Get the updated interaction
            doc = doc_ref.get()
            interaction_data = doc.to_dict()
            interaction_data['id'] = doc.id
            interaction_data['student_id'] = student_id
            
            # Convert timestamps
            interaction_data = self.convert_timestamps_in_dict(interaction_data, 
                ['timestamp', 'created_at'])
            
            return interaction_data
        except Exception as e:
            logger.error(f"Error updating interaction {id}: {e}")
            raise
    
    def delete(self, id: str) -> bool:
        """Delete interaction"""
        try:
            # This method needs student_id to be passed in filters
            return False  # This should be handled by the service layer
        except Exception as e:
            logger.error(f"Error deleting interaction {id}: {e}")
            return False
