from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base

DATABASE_URL = "mysql+pymysql://root:123456@localhost:3306/manage_student_db"

Base = declarative_base()

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(autoflush=False,autocommit=False,bind=engine)


def get_db():
    try:
        db = SessionLocal()
        yield db
    finally:
        db.close()
