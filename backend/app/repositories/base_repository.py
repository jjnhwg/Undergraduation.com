"""
Base Repository Pattern
"""
from abc import ABC, abstractmethod
from typing import List, Optional, Dict, Any
from datetime import datetime
from firebase_admin import firestore

class BaseRepository(ABC):
    """Base repository interface"""
    
    def __init__(self, db: firestore.Client, collection_name: str):
        self.db = db
        self.collection_name = collection_name
    
    def convert_firestore_timestamp(self, timestamp):
        """Convert Firestore timestamp to datetime"""
        if timestamp and hasattr(timestamp, 'to_datetime'):
            return timestamp.to_datetime()
        return timestamp
    
    def convert_timestamps_in_dict(self, data_dict: Dict[str, Any], timestamp_fields: List[str]) -> Dict[str, Any]:
        """Convert Firestore timestamps in a dictionary"""
        for field in timestamp_fields:
            if field in data_dict and data_dict[field]:
                data_dict[field] = self.convert_firestore_timestamp(data_dict[field])
        return data_dict
    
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
