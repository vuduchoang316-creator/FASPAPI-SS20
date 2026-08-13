from typing import Any, Optional

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class BaseResponse(BaseModel):
    status_code:int 
    message:str
    data:Optional[Any] = None
    errors:Optional[Any] = None
    time_stamp:str
    path:str


class CreateStudent(BaseModel):
    student_code: str = Field(min_length=3,max_length=20)
    full_name: str = Field(min_length=2,max_length=100)
    email: EmailStr
    age:int = Field(ge=16,le=60)
    gender: str
    class_id: int

class UpdateStudent(BaseModel):
    student_code : Optional[str] = None
    full_none : Optional[str] = None
    email : Optional[str] = None
    age : Optional[int] = None
    gender : Optional[str] = None
    class_id: Optional[int] = None

class ClassroomResponse(BaseModel):
    class_code: str
    class_name: str
    max_students: int 
    status: str

    model_config = ConfigDict(from_attributes=True)

class StudentResponse(BaseModel):
    id:int
    student_code:str
    full_name:str
    email:str
    age:int
    gender:str
    classroom: ClassroomResponse

    model_config = ConfigDict(from_attributes=True)
