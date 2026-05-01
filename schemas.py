from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    name: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    name: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Books(BaseModel):
    title: Optional[str]=None
    author: Optional[str]=None
    isbn: Optional[str]=None
    available_quantity: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadBooks(BaseModel):
    title: Optional[str]=None
    author: Optional[str]=None
    isbn: Optional[str]=None
    available_quantity: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Issuances(BaseModel):
    user_id: Optional[Union[int, float]]=None
    book_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    due_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadIssuances(BaseModel):
    user_id: Optional[Union[int, float]]=None
    book_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    due_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Fines(BaseModel):
    issuance_id: Optional[Union[int, float]]=None
    amount: Optional[float]=None
    is_paid: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadFines(BaseModel):
    issuance_id: Optional[Union[int, float]]=None
    amount: Optional[float]=None
    is_paid: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostBooks(BaseModel):
    title: Optional[str]=None
    author: Optional[str]=None
    isbn: Optional[str]=None
    available_quantity: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutBooksId(BaseModel):
    id: Union[int, float] = Field(...)
    title: Optional[str]=None
    author: Optional[str]=None
    isbn: Optional[str]=None
    available_quantity: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostFines(BaseModel):
    issuance_id: Optional[Union[int, float]]=None
    amount: Optional[Any]=None
    is_paid: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutFinesId(BaseModel):
    id: Union[int, float] = Field(...)
    issuance_id: Optional[Union[int, float]]=None
    amount: Optional[Any]=None
    is_paid: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostIssuances(BaseModel):
    user_id: Optional[Union[int, float]]=None
    book_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    due_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutIssuancesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    book_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    due_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    name: str = Field(..., max_length=100)
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetBooksIdQueryParams(BaseModel):
    """Query parameter validation for get_books_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBooksIdQueryParams(BaseModel):
    """Query parameter validation for delete_books_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFinesIdQueryParams(BaseModel):
    """Query parameter validation for get_fines_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFinesIdQueryParams(BaseModel):
    """Query parameter validation for delete_fines_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetIssuancesIdQueryParams(BaseModel):
    """Query parameter validation for get_issuances_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteIssuancesIdQueryParams(BaseModel):
    """Query parameter validation for delete_issuances_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
