from sqlmodel import SQLModel, Field
from typing import Optional
import datetime

class Note(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    content: str
    tags: str = ''
    created_at: datetime.datetime = Field(default_factory=datetime.datetime.utcnow)

class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    email: str
    hashed_password: str
