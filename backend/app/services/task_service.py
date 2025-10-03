"""
Task Service
"""
from typing import List, Optional, Dict, Any
from .base_service import BaseService
from ..repositories.task_repository import TaskRepository
from ..models import Task, TaskCreate, TaskUpdate

class TaskService(BaseService):
    def __init__(self, task_repository: TaskRepository):
        self.task_repository = task_repository

    async def get_tasks(
        self,
        assignee_uid: Optional[str] = None,
        status: Optional[str] = None,
        student_id: Optional[str] = None
    ) -> List[Task]:
        """Get tasks with optional filters"""
        return await self.task_repository.get_tasks(
            assignee_uid=assignee_uid,
            status=status,
            student_id=student_id
        )

    async def get_task(self, task_id: str) -> Optional[Task]:
        """Get a single task by ID"""
        return await self.task_repository.get_task(task_id)

    async def create_task(self, task: TaskCreate) -> Task:
        """Create a new task"""
        return await self.task_repository.create_task(task)

    async def update_task(self, task_id: str, task_update: TaskUpdate) -> Optional[Task]:
        """Update an existing task"""
        return await self.task_repository.update_task(task_id, task_update)

    async def delete_task(self, task_id: str) -> bool:
        """Delete a task"""
        return await self.task_repository.delete_task(task_id)

    async def get_tasks_by_assignee(self, assignee_uid: str) -> List[Task]:
        """Get all tasks assigned to a specific user"""
        return await self.task_repository.get_tasks_by_assignee(assignee_uid)

    async def get_tasks_by_student(self, student_id: str) -> List[Task]:
        """Get all tasks for a specific student"""
        return await self.task_repository.get_tasks_by_student(student_id)

    # Implement abstract methods from BaseService
    async def get_by_id(self, id: str) -> Optional[Task]:
        """Get task by ID (required by BaseService)"""
        return await self.get_task(id)
    
    async def get_all(self, filters: Optional[Dict[str, Any]] = None) -> List[Task]:
        """Get all tasks with optional filters (required by BaseService)"""
        return await self.get_tasks(
            assignee_uid=filters.get('assignee_uid') if filters else None,
            status=filters.get('status') if filters else None,
            student_id=filters.get('student_id') if filters else None
        )
    
    async def create(self, data: Dict[str, Any]) -> Task:
        """Create new task (required by BaseService)"""
        from ..models import TaskCreate
        task_create = TaskCreate(**data)
        return await self.create_task(task_create)
    
    async def update(self, id: str, data: Dict[str, Any]) -> Optional[Task]:
        """Update task (required by BaseService)"""
        from ..models import TaskUpdate
        task_update = TaskUpdate(**data)
        return await self.update_task(id, task_update)
    
    async def delete(self, id: str) -> bool:
        """Delete task (required by BaseService)"""
        return await self.delete_task(id)
