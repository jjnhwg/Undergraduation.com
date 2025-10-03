"""
Task API Routes
"""
from fastapi import APIRouter, HTTPException, Depends
from typing import List, Optional
from ...core.container import container
from ...models import Task, TaskCreate, TaskUpdate

router = APIRouter()

@router.get("/", response_model=List[Task])
async def get_tasks(
    assignee_uid: Optional[str] = None,
    status: Optional[str] = None,
    student_id: Optional[str] = None
):
    """Get all tasks with optional filters"""
    try:
        task_service = container.task_service()
        tasks = await task_service.get_tasks(
            assignee_uid=assignee_uid,
            status=status,
            student_id=student_id
        )
        return tasks
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{task_id}", response_model=Task)
async def get_task(task_id: str):
    """Get a single task by ID"""
    try:
        task_service = container.task_service()
        task = await task_service.get_task(task_id)
        if not task:
            raise HTTPException(status_code=404, detail="Task not found")
        return task
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/", response_model=Task)
async def create_task(task: TaskCreate):
    """Create a new task"""
    try:
        task_service = container.task_service()
        created_task = await task_service.create_task(task)
        return created_task
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.put("/{task_id}", response_model=Task)
async def update_task(task_id: str, task_update: TaskUpdate):
    """Update an existing task"""
    try:
        task_service = container.task_service()
        updated_task = await task_service.update_task(task_id, task_update)
        if not updated_task:
            raise HTTPException(status_code=404, detail="Task not found")
        return updated_task
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.delete("/{task_id}")
async def delete_task(task_id: str):
    """Delete a task"""
    try:
        task_service = container.task_service()
        success = await task_service.delete_task(task_id)
        if not success:
            raise HTTPException(status_code=404, detail="Task not found")
        return {"message": "Task deleted successfully"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/assignee/{assignee_uid}", response_model=List[Task])
async def get_tasks_by_assignee(assignee_uid: str):
    """Get all tasks assigned to a specific user"""
    try:
        task_service = container.task_service()
        tasks = await task_service.get_tasks_by_assignee(assignee_uid)
        return tasks
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/student/{student_id}", response_model=List[Task])
async def get_tasks_by_student(student_id: str):
    """Get all tasks for a specific student"""
    try:
        task_service = container.task_service()
        tasks = await task_service.get_tasks_by_student(student_id)
        return tasks
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
