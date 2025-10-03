"""
Dependency Injection Container
"""
from typing import Dict, Any, Type, TypeVar, Callable

T = TypeVar('T')

class Container:
    """Simple dependency injection container"""
    
    def __init__(self):
        self._services: Dict[str, Any] = {}
        self._factories: Dict[str, Callable] = {}
        self._singletons: Dict[str, Any] = {}
    
    def register_singleton(self, interface: Type[T], implementation: Type[T]) -> None:
        """Register a singleton service"""
        self._services[interface.__name__] = implementation
        self._singletons[interface.__name__] = None
    
    def register_transient(self, interface: Type[T], implementation: Type[T]) -> None:
        """Register a transient service"""
        self._services[interface.__name__] = implementation
    
    def register_factory(self, interface: Type[T], factory: Callable[[], T]) -> None:
        """Register a factory function"""
        self._factories[interface.__name__] = factory
    
    def register_instance(self, interface: Type[T], instance: T) -> None:
        """Register a specific instance"""
        self._services[interface.__name__] = instance
    
    def get(self, interface: Type[T]) -> T:
        """Get a service instance"""
        interface_name = interface.__name__
        
        # Check if it's a singleton that's already created
        if interface_name in self._singletons and self._singletons[interface_name] is not None:
            return self._singletons[interface_name]
        
        # Check if it's a factory
        if interface_name in self._factories:
            instance = self._factories[interface_name]()
            if interface_name in self._singletons:
                self._singletons[interface_name] = instance
            return instance
        
        # Check if it's a registered service
        if interface_name in self._services:
            service_class = self._services[interface_name]
            
            # If it's already an instance, return it
            if not isinstance(service_class, type):
                return service_class
            
            # Create new instance
            instance = service_class()
            
            # If it's a singleton, cache it
            if interface_name in self._singletons:
                self._singletons[interface_name] = instance
            
            return instance
        
        raise ValueError(f"Service {interface_name} not registered")
    
    def clear(self) -> None:
        """Clear all registrations (useful for testing)"""
        self._services.clear()
        self._factories.clear()
        self._singletons.clear()
    
    # Convenience methods for services
    def task_service(self):
        """Get task service instance"""
        from ..services.task_service import TaskService
        return self.get(TaskService)
    
    def student_service(self):
        """Get student service instance"""
        from ..services.student_service import StudentService
        return self.get(StudentService)
    
    def college_service(self):
        """Get college service instance"""
        from ..services.college_service import CollegeService
        return self.get(CollegeService)
    
    def interaction_service(self):
        """Get interaction service instance"""
        from ..services.interaction_service import InteractionService
        return self.get(InteractionService)
    
    def communication_service(self):
        """Get communication service instance"""
        from ..services.communication_service import CommunicationService
        return self.get(CommunicationService)
    
    def note_service(self):
        """Get note service instance"""
        from ..services.note_service import NoteService
        return self.get(NoteService)

# Global container instance
container = Container()
