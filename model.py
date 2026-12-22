from database import base
from sqlalchemy import Column,String
from sqlalchemy.dialects.postgresql import UUID
import uuid

class Note(base):
    __tablename__ = "notes"
    id = Column(UUID(as_uuid=True),primary_key = True,default = uuid.uuid4)
    title = Column(String(100),nullable = False)
    text = Column(String,nullable = False)


