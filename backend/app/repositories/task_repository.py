"""
Task Repository
"""
from typing import List, Optional
from datetime import datetime
from .base_repository import BaseRepository
from ..models import Task, TaskCreate, TaskUpdate

class TaskRepository(BaseRepository):
    def __init__(self, db):
        super().__init__(db, "tasks")

    async def get_tasks(
        self,
        assignee_uid: Optional[str] = None,
        status: Optional[str] = None,
        student_id: Optional[str] = None
    ) -> List[Task]:
        """Get tasks with optional filters"""
        try:
            query = self.db.collection(self.collection_name)
            
            if assignee_uid:
                query = query.where("assignee_uid", "==", assignee_uid)
            if status:
                query = query.where("status", "==", status)
            if student_id:
                query = query.where("student_id", "==", student_id)
            
            docs = query.stream()
            tasks = []
            
            for doc in docs:
                task_data = doc.to_dict()
                task_data['id'] = doc.id
                
                # Fetch student information
                try:
                    student_doc = self.db.collection("students").document(task_data['student_id']).get()
                    if student_doc.exists:
                        student_data = student_doc.to_dict()
                        task_data['student_name'] = student_data.get('name', 'Unknown Student')
                        task_data['student_email'] = student_data.get('email', '')
                    else:
                        task_data['student_name'] = 'Unknown Student'
                        task_data['student_email'] = ''
                except Exception as e:
                    print(f"Error fetching student data for task {doc.id}: {str(e)}")
                    task_data['student_name'] = 'Unknown Student'
                    task_data['student_email'] = ''
                
                tasks.append(Task(**task_data))
            
            return tasks
        except Exception as e:
            print(f"Error getting tasks: {str(e)}")
            return []

    async def get_task(self, task_id: str) -> Optional[Task]:
        """Get a single task by ID"""
        try:
            doc = self.db.collection(self.collection_name).document(task_id).get()
            if doc.exists:
                task_data = doc.to_dict()
                task_data['id'] = doc.id
                return Task(**task_data)
            return None
        except Exception as e:
            print(f"Error getting task {task_id}: {str(e)}")
            return None

    async def create_task(self, task: TaskCreate) -> Task:
        """Create a new task"""
        try:
            task_data = task.model_dump()
            task_data['created_at'] = datetime.now()
            task_data['updated_at'] = datetime.now()
            
            doc_ref = self.db.collection(self.collection_name).add(task_data)
            task_id = doc_ref[1].id
            
            # Get the created task
            created_task = await self.get_task(task_id)
            return created_task
        except Exception as e:
            print(f"Error creating task: {str(e)}")
            raise e

    async def update_task(self, task_id: str, task_update: TaskUpdate) -> Optional[Task]:
        """Update an existing task"""
        try:
            update_data = task_update.model_dump(exclude_unset=True)
            update_data['updated_at'] = datetime.now()
            
            # If status is being updated to completed, set completed_at
            if 'status' in update_data and update_data['status'] == 'completed':
                update_data['completed_at'] = datetime.now()
            
            self.db.collection(self.collection_name).document(task_id).update(update_data)
            
            # Get the updated task
            updated_task = await self.get_task(task_id)
            return updated_task
        except Exception as e:
            print(f"Error updating task {task_id}: {str(e)}")
            return None

    async def delete_task(self, task_id: str) -> bool:
        """Delete a task"""
        try:
            self.db.collection(self.collection_name).document(task_id).delete()
            return True
        except Exception as e:
            print(f"Error deleting task {task_id}: {str(e)}")
            return False

    async def get_tasks_by_assignee(self, assignee_uid: str) -> List[Task]:
        """Get all tasks assigned to a specific user"""
        return await self.get_tasks(assignee_uid=assignee_uid)

    async def get_tasks_by_student(self, student_id: str) -> List[Task]:
        """Get all tasks for a specific student"""
        return await self.get_tasks(student_id=student_id)

    # Required abstract methods from BaseRepository
    def get_by_id(self, id: str) -> Optional[dict]:
        """Get task by ID"""
        try:
            doc = self.db.collection(self.collection_name).document(id).get()
            if doc.exists:
                task_data = doc.to_dict()
                task_data['id'] = doc.id
                return task_data
            return None
        except Exception as e:
            print(f"Error getting task {id}: {str(e)}")
            return None

    def get_all(self, filters: Optional[dict] = None) -> List[dict]:
        """Get all tasks with optional filters"""
        try:
            query = self.db.collection(self.collection_name)
            
            if filters:
                for key, value in filters.items():
                    query = query.where(key, "==", value)
            
            docs = query.stream()
            tasks = []
            
            for doc in docs:
                task_data = doc.to_dict()
                task_data['id'] = doc.id
                tasks.append(task_data)
            
            return tasks
        except Exception as e:
            print(f"Error getting tasks: {str(e)}")
            return []

    def create(self, data: dict) -> dict:
        """Create a new task"""
        try:
            data['created_at'] = datetime.now()
            data['updated_at'] = datetime.now()
            
            doc_ref = self.db.collection(self.collection_name).add(data)
            task_id = doc_ref[1].id
            
            # Get the created task
            created_task = self.get_by_id(task_id)
            return created_task
        except Exception as e:
            print(f"Error creating task: {str(e)}")
            raise e

    def update(self, id: str, data: dict) -> dict:
        """Update an existing task"""
        try:
            update_data = data.copy()
            update_data['updated_at'] = datetime.now()
            
            # If status is being updated to completed, set completed_at
            if 'status' in update_data and update_data['status'] == 'completed':
                update_data['completed_at'] = datetime.now()
            
            self.db.collection(self.collection_name).document(id).update(update_data)
            
            # Get the updated task
            updated_task = self.get_by_id(id)
            return updated_task
        except Exception as e:
            print(f"Error updating task {id}: {str(e)}")
            return None

    def delete(self, id: str) -> bool:
        """Delete a task"""
        try:
            self.db.collection(self.collection_name).document(id).delete()
            return True
        except Exception as e:
            print(f"Error deleting task {id}: {str(e)}")
            return False
