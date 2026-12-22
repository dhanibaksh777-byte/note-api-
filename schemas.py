from pydantic import BaseModel
from uuid import UUID



class CreateNote(BaseModel):
    title : str
    text : str

class NoteResponse(BaseModel):
    id : UUID
    title : str

    class Config():
        from_attributes = True