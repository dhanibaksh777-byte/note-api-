from sqlalchemy import create_engine
from sqlalchemy.orm import decalarative_base,sessionmaker
from dotenv import load_dotenv
import os



load_dotenv()


database_url = os.getenv("DATABASE_URL")
if not database_url:
    raise RuntimeError("database url not found please check your .env file")

engine = create_engine(database_url)
SessionLocal = sessionmaker(bind=engine)
base = decalarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

