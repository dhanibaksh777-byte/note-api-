from pydantic import BaseModel
from sqlalchemy import String
from uuid import UUID



class CreateNote(BaseModel):
    text = String

class NoteResponse(BaseModel):
    id = UUID
    text = String

