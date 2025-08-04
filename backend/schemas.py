from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional

# ----------------- User -----------------

class UserCreate(BaseModel):
    email: EmailStr
    password: str

class UserOut(BaseModel):
    id: int
    email: EmailStr

    class Config:
        orm_mode = True


# ----------------- Chat -----------------

class ChatSessionOut(BaseModel):
    id: int
    title: Optional[str]
    created_at: datetime

    class Config:
        orm_mode = True

class ChatMessageIn(BaseModel):
    message: str

class ChatMessageOut(BaseModel):
    id: int
    message: str
    response: str
    timestamp: datetime

    class Config:
        orm_mode = True