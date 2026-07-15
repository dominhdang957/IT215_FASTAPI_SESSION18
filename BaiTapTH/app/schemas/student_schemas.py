from pydantic import BaseModel,ConfigDict
from enum import Enum
from typing import Optional,Any
from datetime import datetime,timezone
from fastapi.requests import Request

class STUDENT_STATUS(str,Enum):
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"


class StudentBase(BaseModel):
    id: int
    full_name : str
    status : STUDENT_STATUS

class DepartmentResponse(BaseModel):
    id: int
    name: str
    model_config = ConfigDict(from_attributes=True) 

class CourseResponse(BaseModel):
    id: int
    name: str
    status: str
    model_config = ConfigDict(from_attributes=True)

class StudentResponse(StudentBase):
    pass
    department: DepartmentResponse
    course: list[CourseResponse]

    model_config = ConfigDict(from_attributes=True)


class EnrollmentRequest(BaseModel):
    student_id : int
    course_id : int


class StandardResponse(BaseModel):
    statusCode : int
    data       : Optional[Any] | None
    error      : Optional[Any] | None
    message    : str
    path       : str
    timestamp  : datetime

def response_standard(statusCode:int, data:Optional[Any]|None,error:Optional[Any]|None,message:str,request:Request):
    return StandardResponse(
        statusCode=statusCode,
        data= data,
        error=error,
        message=message,
        path=request.url.path,
        timestamp=datetime.now(timezone.utc)
    )
