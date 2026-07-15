from sqlalchemy import create_engine
from fastapi import Depends
from sqlalchemy.orm import declarative_base, sessionmaker, Session
from typing import Annotated 

DATABASE_URL = "mysql+pymysql://root:12345678@127.0.0.1:3306/company_db"
engine = create_engine(
    DATABASE_URL
    # connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()
        
database = Annotated[Session, Depends(get_db)]
