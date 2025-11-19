from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from app.db import models, session
from passlib.context import CryptContext
import jwt, os

router = APIRouter()
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
JWT_SECRET = os.getenv('JWT_SECRET', 'devsecret')

class Register(BaseModel):
    email: str
    password: str

@router.post('/register')
async def register(payload: Register):
    db = session.get_db()
    # NOTE: simplified logic for scaffold
    hashed = pwd_context.hash(payload.password)
    user = models.User(email=payload.email, hashed_password=hashed)
    db.add(user)
    db.commit()
    db.refresh(user)
    return {"email": user.email, "id": user.id}

class Login(BaseModel):
    email: str
    password: str

@router.post('/login')
async def login(payload: Login):
    db = session.get_db()
    user = db.query(models.User).filter(models.User.email==payload.email).first()
    if not user or not pwd_context.verify(payload.password, user.hashed_password):
        raise HTTPException(status_code=401, detail='Invalid credentials')
    token = jwt.encode({"sub": user.email}, JWT_SECRET, algorithm='HS256')
    return {"access_token": token}
