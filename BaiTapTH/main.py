from fastapi import FastAPI
from database import Base,engine
from app.routers.student_routers import student_router
import app.models.student_model

app = FastAPI(
    title="Student API"
)

Base.metadata.create_all(bind = engine)

app.include_router(student_router)