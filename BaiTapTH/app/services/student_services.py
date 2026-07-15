from sqlalchemy.orm import Session,joinedload
from app.models import student_model
from app.schemas import student_schemas
from sqlalchemy import select

def get_đetail_student(student_id : int,db:Session):
    student = db.query(student_model.Student).options(joinedload(student_model.Student.department)).filter(student_model.Student.id == student_id).first()
    if not student:
        return None
    
    return student

def enrollment_create(enrolment_data:student_schemas.EnrollmentRequest,db:Session):
    student = (
        db.query(student_model.Student)
        .filter(student_model.Student.id == enrolment_data.student_id)
        .first()
    )

    if student is None:
        return None  # hoặc raise HTTPException(404, "Student not found")

    # 2. Kiểm tra trạng thái ACTIVE
    if student.status != "ACTIVE":
        return "Student is not ACTIVE"

    # 3. Kiểm tra khóa học có tồn tại không
    course = (
        db.query(student_model.Course)
        .filter(student_model.Course.id == enrolment_data.course_id)
        .first()
    )

    if course is None:
        return None  # hoặc raise HTTPException(404, "Course not found")

    # 4. Kiểm tra khóa học OPEN
    if course.status != "OPEN":
        return "Course is CLOSED"

    # 5. Kiểm tra đã đăng ký chưa
    enrollment = db.execute(
        select(student_model.student_course).where(
            student_model.student_course.c.student_id == enrolment_data.student_id,
            student_model.student_course.c.course_id == enrolment_data.course_id
        )
    ).first()

    if enrollment:
        return "Student has already enrolled"

    # 6. Thêm đăng ký mới
    db.execute(
        student_model.student_course.insert().values(
            student_id=enrolment_data.student_id,
            course_id=enrolment_data.course_id
        )
    )

    db.commit()

    return {
        "message": "Enrollment created successfully"
    }