from pydantic import BaseModel, Field, field_validator
from typing import Optional, List

#Books

class BookCreate(BaseModel):
    title: str = Field(min_length=1)
    author_id: int = Field(gt=0)
    pages: int = Field(gt=0)
    
    @field_validator('title')
    @classmethod
    def check_spaces(cls, value: str):
        cleaned = value.strip()
        if not cleaned:
            raise ValueError('Строка не может состоять только из пробелов')
        return cleaned
    

class BookUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=1)
    author_id: Optional[int] = Field(gt=0, default=None)
    pages: Optional[int] = Field(default=None, gt=0)
    
    @field_validator('title')
    @classmethod
    def check_optional_spaces(cls, value: str):
        if value is not None:
            cleaned = value.strip()
            if not cleaned:
                raise ValueError('Строка не может состоять только из пробелов')
            return cleaned
        return value
    
    
#Authors


class AuthorCreate(BaseModel):
    name: str = Field(min_length=1)
    age: int = Field(gt=0)
    bio: Optional[str] = Field(default=None, min_length=1)
    
    @field_validator('name')
    @classmethod
    def check_spaces_authors(cls, value: str):
        cleaned = value.strip()
        if not cleaned:
            raise ValueError('Строка не может состоять только из пробелов')
        return cleaned

class AuthorUpdate(BaseModel):
    name: Optional[str] = Field(default=None, min_length=1)
    age: Optional[int] = Field(default=None, gt=0)
    bio: Optional[str] = Field(default=None, min_length=1)
    
    @field_validator('name')
    @classmethod
    def check_optional_spaces_authors(cls, value: str):
        if value is not None:
            cleaned = value.strip()
            if not cleaned:
                raise ValueError('Строка не может состоять только из пробелов')
            return cleaned
        return value
    

#Response models

class AuthorResponse(BaseModel):
    id: int
    name: str
    age: int
    bio: Optional[str]
    
    class Config:
        from_attributes = True #позволяет pydantic читать orm объекты
        

class BookResponse(BaseModel):
    id: int
    title: str
    pages: int
    is_read: bool
    author: AuthorResponse
    
    class Config:
        from_attributes = True
        
#Response paginated models

class PaginatedAuthors(BaseModel):
    total: int
    skip: int
    limit: int
    items: list[AuthorResponse]
    

class PaginatedBooks(BaseModel):
    total: int
    skip: int
    limit: int
    items: list[BookResponse]
    

#Users models

class UserCreate(BaseModel):
    username: str = Field(min_length=3, max_length=50)
    password: str = Field(min_length=8, max_length=72)
    
    @field_validator('username')
    @classmethod
    def check_spaces(cls, value: str):
        cleaned = value.strip()
        if not cleaned:
            raise ValueError('Строка не может состоять только из пробелов')
        return cleaned
    
class UserResponse(BaseModel):
    id: int
    username: str
    
    class Config:
        from_attributes = True
        
class Token(BaseModel):
    access_token: str
    token_type: str