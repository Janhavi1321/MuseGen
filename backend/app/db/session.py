from sqlmodel import create_engine, Session, SQLModel
from app.core.config import DATABASE_URL
import os

engine = create_engine(DATABASE_URL, echo=False, connect_args={'check_same_thread': False} if DATABASE_URL.startswith('sqlite') else {})

def init_db():
    SQLModel.metadata.create_all(engine)

def get_db():
    return Session(engine)
