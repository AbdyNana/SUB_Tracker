from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import datetime

class ParseTextRequest(BaseModel):
    user_id: str
    text: str

    model_config = ConfigDict(from_attributes=True)

class TaskCreate(BaseModel):
    user_id: str
    raw_text: str
    title: str
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None
    is_recurring: bool = False
    rrule: Optional[str] = None
    status: str = "pending"
    action_link: Optional[str] = None

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None
    is_recurring: Optional[bool] = None
    rrule: Optional[str] = None
    status: Optional[str] = None
    raw_text: Optional[str] = None
    action_link: Optional[str] = None

class TaskResponse(BaseModel):
    id: str
    user_id: str
    raw_text: Optional[str] = None
    title: str
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None
    is_recurring: bool
    rrule: Optional[str] = None
    status: str
    action_link: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)
