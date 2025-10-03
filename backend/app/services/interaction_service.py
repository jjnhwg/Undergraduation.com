"""
Interaction Service
"""
from typing import List, Optional, Dict, Any
from ..repositories.interaction_repository import InteractionRepository
from ..services.base_service import BaseService

class InteractionService(BaseService):
    """Interaction business logic service"""
    
    def __init__(self, interaction_repository: InteractionRepository):
        self.interaction_repository = interaction_repository
    
    def get_by_id(self, id: str) -> Optional[Dict[str, Any]]:
        """Get interaction by ID"""
        return self.interaction_repository.get_by_id(id)
    
    def get_all(self, filters: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
        """Get all interactions with optional filters"""
        return self.interaction_repository.get_all(filters)
    
    def create(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Create new interaction"""
        return self.interaction_repository.create(data)
    
    def update(self, id: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """Update interaction"""
        return self.interaction_repository.update(id, data)
    
    def delete(self, id: str) -> bool:
        """Delete interaction"""
        return self.interaction_repository.delete(id)
