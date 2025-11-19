from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.services.ai_client import AIClient
from app.db import session, models

router = APIRouter()
ai_client = AIClient()

class AIRequest(BaseModel):
    action: str
    note_id: int
    prompt: str = ''

@router.post('/actions')
async def run_action(req: AIRequest):
    db = session.get_db()
    note = db.query(models.Note).filter(models.Note.id==req.note_id).first()
    if not note:
        raise HTTPException(status_code=404, detail='Note not found')
    context = f"Note Title: {note.title}\n\n{note.content}\n\nUser prompt: {req.prompt}"
    if req.action == 'summarize':
        out = await ai_client.summarize(context)
        return {'result': out}
    elif req.action == 'generate_todos':
        out = await ai_client.generate_todos(context)
        return {'result': out}
    else:
        out = await ai_client.generic(context)
        return {'result': out}
