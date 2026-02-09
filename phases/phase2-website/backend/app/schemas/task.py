from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from enum import Enum


class TaskPriority(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"
    urgent = "urgent"


class TaskBase(BaseModel):
    title: str
    description: Optional[str] = None
    category: str
    priority: TaskPriority
    completed: bool = False


class TaskCreate(TaskBase):
    class Config:
        from_attributes = True


class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    category: Optional[str] = None
    priority: Optional[str] = None
    completed: Optional[bool] = None

    class Config:
        from_attributes = True


class TaskResponse(BaseModel):
    id: str
    title: str
    description: Optional[str] = None
    category: str
    priority: TaskPriority
    completed: bool
    owner_id: str
    created_at: datetime

    class Config:
        from_attributes = True