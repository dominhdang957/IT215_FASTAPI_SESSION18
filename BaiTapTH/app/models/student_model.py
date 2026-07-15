from database import Base
from sqlalchemy import Column,Integer,String,ForeignKey,Table
from sqlalchemy.orm import relationship

student_course = Table("enrollments",Base.metadata,Column("student_id",Integer,ForeignKey("students.id"),primary_key=True),
                       Column("course_id",Integer,ForeignKey("courses.id"),primary_key=True))

class Department(Base):
    __tablename__ = "departments"
    id = Column(Integer,primary_key=True,index=True)
    name = Column(String(100),nullable=False)

    student = relationship("Student",back_populates="department")

class Student(Base):
    __tablename__ = "students"
    id = Column(Integer,primary_key=True,index=True)
    full_name = Column(String(100),nullable=False)
    status = Column(String(20),nullable=False,default="ACTIVE")
    department_id = Column(Integer,ForeignKey("departments.id"))

    department = relationship("Department",back_populates="student")
    course = relationship("Course",back_populates="student",secondary=student_course)

class Course(Base):
    __tablename__ = "courses"
    id = Column(Integer,primary_key=True,index=True)
    name = Column(String(100),nullable=False)
    status = Column(String(20),nullable=False)

    student = relationship("Student",back_populates="course",secondary=student_course)

