from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    username: Optional[str]=None
    settings_json: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    username: Optional[str]=None
    settings_json: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Tasks(BaseModel):
    user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    due_date_dt: Optional[Any]=None
    priority: Optional[Union[int, float]]=None
    is_completed: Optional[Union[int, float]]=None


class ReadTasks(BaseModel):
    user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    due_date_dt: Optional[Any]=None
    priority: Optional[Union[int, float]]=None
    is_completed: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True


class Tags(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadTags(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class TaskTags(BaseModel):
    task_id: int
    tag_id: int


class ReadTaskTags(BaseModel):
    task_id: int
    tag_id: int
    class Config:
        from_attributes = True




class PostTags(BaseModel):
    user_id: Optional[Any]=None
    name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    username: Optional[str]=None
    settings_json: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Any = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    username: Optional[str]=None
    settings_json: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTasks(BaseModel):
    user_id: Optional[Any]=None
    title: Optional[str]=None
    due_date_dt: Optional[str]=None
    priority: Optional[Any]=None
    is_completed: Optional[Any]=None

    class Config:
        from_attributes = True



class PostTaskTags(BaseModel):
    task_id: Any = Field(...)
    tag_id: Any = Field(...)

    class Config:
        from_attributes = True



class PutTagsId(BaseModel):
    id: Any = Field(...)
    user_id: Optional[Any]=None
    name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTaskTagsTaskId(BaseModel):
    task_id: Any = Field(...)
    tag_id: Any = Field(...)

    class Config:
        from_attributes = True



class PutTasksId(BaseModel):
    id: Any = Field(...)
    user_id: Optional[Any]=None
    title: Optional[str]=None
    due_date_dt: Optional[str]=None
    priority: Optional[Any]=None
    is_completed: Optional[Any]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTaskTagsTaskIdQueryParams(BaseModel):
    """Query parameter validation for get_task_tags_task_id"""
    task_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteTaskTagsTaskIdQueryParams(BaseModel):
    """Query parameter validation for delete_task_tags_task_id"""
    task_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteTasksIdQueryParams(BaseModel):
    """Query parameter validation for delete_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTasksIdQueryParams(BaseModel):
    """Query parameter validation for get_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTagsIdQueryParams(BaseModel):
    """Query parameter validation for delete_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTagsIdQueryParams(BaseModel):
    """Query parameter validation for get_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
