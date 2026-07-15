from fastapi import APIRouter,Depends,status
from database import get_db
from sqlalchemy.orm import Session
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from app.services import student_services
from app.schemas import student_schemas
from fastapi.requests import Request



student_router = APIRouter(
    prefix="/students",
    tags=["Students"]
)

@student_router.get("/test-connection")
def test_connection(db:Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        return {"message":"Kết nối thành công database"}
    except SQLAlchemyError:
        return {"message":"Không kết nối được lỗi "}
    
@student_router.get("/{student_id}")
def get_detail_student(student_id:int,request:Request,db:Session = Depends(get_db)):
    student = student_services.get_đetail_student(student_id,db)
    if student is None:
           return student_schemas.response_standard(status.HTTP_404_NOT_FOUND,None,"Get student Not found","Lấy sinh viên thât bại",request)

    return student_schemas.response_standard(status.HTTP_200_OK,student_schemas.StudentResponse.model_validate(student),None,"Lấy sinh viên thành công",request)

@student_router.post(
    "/enrollments",
    status_code=status.HTTP_201_CREATED
)
def create_enrollment(
    enrollment_data: student_schemas.EnrollmentRequest,
    db: Session = Depends(get_db)
):
    return student_services.enrollment_create(enrollment_data, db)