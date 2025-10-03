"""
Base Service
"""
from abc import ABC, abstractmethod
from typing import List, Optional, Dict, Any

class BaseService(ABC):
    """Base service interface"""
    
    @abstractmethod
    def get_by_id(self, id: str) -> Optional[Dict[str, Any]]:
        """Get entity by ID"""
        pass
    
    @abstractmethod
    def get_all(self, filters: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
        """Get all entities with optional filters"""
        pass
    
    @abstractmethod
    def create(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Create new entity"""
        pass
    
    @abstractmethod
    def update(self, id: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """Update entity"""
        pass
    
    @abstractmethod
    def delete(self, id: str) -> bool:
        """Delete entity"""
        pass
