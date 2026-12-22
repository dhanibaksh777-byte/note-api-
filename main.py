from fastapi import FastAPI,Depends
from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from database import engine,get_db
from model import Note
from uuid import UUID
import model
from schemas import NoteResponse,CreateNote



model.base.metadata.create_all(bind = engine)


app = FastAPI(title="NotesAPI")


@app.post("/create_note",response_model=NoteResponse)
def new_note(new_note : CreateNote,db :Session = Depends(get_db)):
    note = Note(title = new_note.title,text = new_note.text)
    db.add(note)
    db.commit()
    db.refresh(note)
    return note


@app.get("/get_note")
def get_note(title : str,db : Session = Depends(get_db)):
    note = db.query(Note).filter(Note.title == title).first()
    if not note:
        raise HTTPException(status_code=404,detail="note not found!")
    return note


@app.get("/get_all_notes")
def get_all_notes(db : Session = Depends(get_db)):
    note = db.query(Note).all()
    return note



@app.delete("/delete_note")
def delete_note(title : str,db : Session = Depends(get_db)):
    note = db.query(Note).filter(Note.title == title).first()
    if not note:
        raise HTTPException(status_code=404,detail="note not found!")
    db.delete(note)
    db.commit()
    return {"message" : "note deleted!"}

    
@app.patch("/update_note")
def update_note(note_id : UUID,new_title : str,new_text : str,db : Session = Depends(get_db)):
    note = db.query(Note).filter(Note.id == note_id).first()
    if not note:
        raise HTTPException(status_code = 404,detail="note not found!")

    note.title = new_title
    note.text = new_text
    db.add(note)
    db.commit()
    db.refresh(note)
    return {"message" : "note updated!"}
