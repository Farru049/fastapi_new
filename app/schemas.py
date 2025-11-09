from pydantic import BaseModel
from typing import Optional

class PersonBase(BaseModel):
    Id: int
    Name : str
    Email : str

class PersonCreate(BaseModel):
    Id : int
    Name : str
    Email : str

class PersonUpdate(BaseModel):
    Name: Optional[str] = None 
    Email : Optional[str] = None

class PersonResponse(BaseModel):
    Id : int
    Name : str
    Email : str

    class Config:
        from_attributes = True

class DepartmentCreate(BaseModel):
    Id: int
    Name : str
    Manager_Id : int
    Role : Optional[str] = None

class DepartmentUpdate(BaseModel):
    Name: Optional[str] = None
    Manager_Id: Optional[int] = None
    Role: Optional[str] = None

class DepartmentResponse(BaseModel):
    Id : int
    Name : str
    Manager_Id : int

    class Config:
        from_attributes = True

class ReviewCreate(BaseModel):
    Id : int
    Description : str

class ReviewResponse(BaseModel):
    Id : int
    Description : str

    class Config:
        from_attributes = True




