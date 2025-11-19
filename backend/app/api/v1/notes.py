from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import List, Optional
from app.db import models, session

router = APIRouter()

class NoteCreate(BaseModel):
    title: str
    content: str
    tags: Optional[List[str]] = []

@router.post('/', status_code=201)
async def create_note(payload: NoteCreate):
    db = session.get_db()
    note = models.Note(title=payload.title, content=payload.content, tags=','.join(payload.tags))
    db.add(note)
    db.commit()
    db.refresh(note)
    return note

@router.get('/', response_model=List[models.Note])
async def list_notes():
    db = session.get_db()
    return db.query(models.Note).all()

@router.get('/{note_id}')
async def get_note(note_id: int):
    db = session.get_db()
    note = db.query(models.Note).filter(models.Note.id==note_id).first()
    if not note:
        raise HTTPException(status_code=404, detail='Note not found')
    return note
