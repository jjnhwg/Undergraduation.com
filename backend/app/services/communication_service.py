"""
Communication Service
"""
from typing import List, Optional, Dict, Any
from datetime import datetime
from ..repositories.communication_repository import CommunicationRepository
from ..repositories.student_repository import StudentRepository
from ..services.base_service import BaseService

class CommunicationService(BaseService):
    """Communication business logic service"""
    
    def __init__(self, communication_repository: CommunicationRepository, student_repository: StudentRepository):
        self.communication_repository = communication_repository
        self.student_repository = student_repository
    
    def get_by_id(self, id: str) -> Optional[Dict[str, Any]]:
        """Get communication by ID"""
        return self.communication_repository.get_by_id(id)
    
    def get_all(self, filters: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
        """Get all communications with optional filters"""
        return self.communication_repository.get_all(filters)
    
    def create(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Create new communication and update student's last_outbound_at if outbound"""
        # Create the communication
        communication = self.communication_repository.create(data)
        
        # If this is an outbound communication, update the student's last_outbound_at
        if data.get('direction') == 'outbound':
            student_id = data.get('student_id')
            if student_id:
                try:
                    # Get the communication timestamp (use current time if not provided)
                    timestamp = data.get('timestamp') or datetime.now()
                    
                    # Update the student's last_outbound_at field
                    self.student_repository.update(student_id, {
                        'last_outbound_at': timestamp,
                        'updated_at': datetime.now()
                    })
                except Exception as e:
                    # Log the error but don't fail the communication creation
                    print(f"Warning: Failed to update student last_outbound_at: {e}")
        
        return communication
    
    def update(self, id: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """Update communication"""
        return self.communication_repository.update(id, data)
    
    def delete(self, id: str) -> bool:
        """Delete communication"""
        return self.communication_repository.delete(id)
