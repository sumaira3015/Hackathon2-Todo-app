from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select, func
from typing import List, Optional
from datetime import datetime
from src.database import get_session
from src.models.task import Task
from src.schemas.task import TaskCreate, TaskResponse, TaskListResponse, TaskUpdate
from src.utils.logging import logger
from src.utils.errors import ServerError, ResourceNotFoundError
from src.services.auth import get_current_user
from src.models.user import User

router = APIRouter()

@router.post("", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
async def create_task(task_in: TaskCreate, current_user: User = Depends(get_current_user), session: Session = Depends(get_session)):
    try:
        # Create task with current user's ID
        task_data = task_in.model_dump()
        task = Task(**task_data, user_id=current_user.id)
        session.add(task)
        session.commit()
        session.refresh(task)
        logger.info(f"Created task with ID: {task.id} for user: {current_user.id}")
        return task
    except Exception as e:
        logger.error(f"Error creating task: {str(e)}", exc_info=True)
        raise ServerError("Failed to create task")

@router.get("", response_model=TaskListResponse)
async def list_tasks(completed: Optional[bool] = None, current_user: User = Depends(get_current_user), session: Session = Depends(get_session)):
    try:
        # Query only tasks belonging to current user
        query = select(Task).where(Task.user_id == current_user.id).order_by(Task.created_at.desc())

        if completed is not None:
            query = query.where(Task.completed == completed)

        tasks = session.exec(query).all()

        # Count query should also respect the filter and user isolation
        count_query = select(func.count()).select_from(Task).where(Task.user_id == current_user.id)
        if completed is not None:
            count_query = count_query.where(Task.completed == completed)

        total = session.exec(count_query).one()

        return TaskListResponse(tasks=tasks, total=total)
    except Exception as e:
        logger.error(f"Error listing tasks: {str(e)}", exc_info=True)
        raise ServerError("Failed to list tasks")

@router.get("/{task_id}", response_model=TaskResponse)
async def get_task(task_id: int, current_user: User = Depends(get_current_user), session: Session = Depends(get_session)):
    try:
        # Get task only if it belongs to current user
        task = session.exec(select(Task).where(Task.id == task_id, Task.user_id == current_user.id)).first()
        if not task:
            raise ResourceNotFoundError(f"Task with ID {task_id} not found")
        return task
    except ResourceNotFoundError:
        raise
    except Exception as e:
        logger.error(f"Error getting task {task_id}: {str(e)}", exc_info=True)
        raise ServerError("Failed to get task")

@router.patch("/{task_id}/complete", response_model=TaskResponse)
async def mark_task_complete(task_id: int, current_user: User = Depends(get_current_user), session: Session = Depends(get_session)):
    try:
        # Get task only if it belongs to current user
        task = session.exec(select(Task).where(Task.id == task_id, Task.user_id == current_user.id)).first()
        if not task:
            raise ResourceNotFoundError(f"Task with ID {task_id} not found")

        task.completed = True
        task.updated_at = datetime.utcnow()
        session.add(task)
        session.commit()
        session.refresh(task)
        logger.info(f"Marked task {task_id} as complete for user: {current_user.id}")
        return task
    except ResourceNotFoundError:
        raise
    except Exception as e:
        logger.error(f"Error marking task {task_id} complete: {str(e)}", exc_info=True)
        raise ServerError("Failed to update task")

@router.patch("/{task_id}/incomplete", response_model=TaskResponse)
async def mark_task_incomplete(task_id: int, current_user: User = Depends(get_current_user), session: Session = Depends(get_session)):
    try:
        # Get task only if it belongs to current user
        task = session.exec(select(Task).where(Task.id == task_id, Task.user_id == current_user.id)).first()
        if not task:
            raise ResourceNotFoundError(f"Task with ID {task_id} not found")

        task.completed = False
        task.updated_at = datetime.utcnow()
        session.add(task)
        session.commit()
        session.refresh(task)
        logger.info(f"Marked task {task_id} as incomplete for user: {current_user.id}")
        return task
    except ResourceNotFoundError:
        raise
    except Exception as e:
        logger.error(f"Error marking task {task_id} incomplete: {str(e)}", exc_info=True)
        raise ServerError("Failed to update task")

@router.put("/{task_id}", response_model=TaskResponse)
async def update_task(task_id: int, task_in: TaskUpdate, current_user: User = Depends(get_current_user), session: Session = Depends(get_session)):
    try:
        # Get task only if it belongs to current user
        task = session.exec(select(Task).where(Task.id == task_id, Task.user_id == current_user.id)).first()
        if not task:
            raise ResourceNotFoundError(f"Task with ID {task_id} not found")

        update_data = task_in.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(task, key, value)

        task.updated_at = datetime.utcnow()
        session.add(task)
        session.commit()
        session.refresh(task)
        logger.info(f"Updated task {task_id} for user: {current_user.id}")
        return task
    except ResourceNotFoundError:
        raise
    except ValueError as e:
        logger.error(f"Validation error updating task {task_id}: {str(e)}", exc_info=True)
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Error updating task {task_id}: {str(e)}", exc_info=True)
        raise ServerError("Failed to update task")

@router.delete("/{task_id}")
async def delete_task(task_id: int, current_user: User = Depends(get_current_user), session: Session = Depends(get_session)):
    try:
        # Get task only if it belongs to current user
        task = session.exec(select(Task).where(Task.id == task_id, Task.user_id == current_user.id)).first()
        if not task:
            raise ResourceNotFoundError(f"Task with ID {task_id} not found")

        session.delete(task)
        session.commit()
        logger.info(f"Deleted task {task_id} for user: {current_user.id}")
        return {"message": "Task deleted successfully", "task_id": task_id}
    except ResourceNotFoundError:
        raise
    except Exception as e:
        logger.error(f"Error deleting task {task_id}: {str(e)}", exc_info=True)
        raise ServerError("Failed to delete task")
