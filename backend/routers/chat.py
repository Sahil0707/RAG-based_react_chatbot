from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..models import ChatSession, ChatMessage, User
from ..schemas import ChatMessageIn, ChatSessionOut, ChatMessageOut
from ..auth import get_current_user
from ..database import SessionLocal
from datetime import datetime
import google.generativeai as genai

# ✅ THIS IS REQUIRED
router = APIRouter()

# Setup Gemini
genai.configure(api_key="AIzaSyCcjR6drliEBdtGKTT9w4tO4nVtTI1B1T8")
model = genai.GenerativeModel("gemini-2.0-flash")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/chat/session", response_model=ChatSessionOut)
def create_session(title: str = "New Chat", db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    session = ChatSession(user_id=user.id, title=title)
    db.add(session)
    db.commit()
    db.refresh(session)
    return session

@router.get("/chat/sessions", response_model=list[ChatSessionOut])
def list_sessions(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    return db.query(ChatSession).filter(ChatSession.user_id == user.id).order_by(ChatSession.created_at.desc()).all()

@router.post("/chat/{session_id}", response_model=ChatMessageOut)
def send_message(session_id: int, data: ChatMessageIn, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    session = db.query(ChatSession).filter_by(id=session_id, user_id=user.id).first()
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")

    prompt = data.message
    try:
        response = model.generate_content(prompt).text
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    chat = ChatMessage(
        user_id=user.id,
        session_id=session_id,
        message=prompt,
        response=response,
        timestamp=datetime.utcnow()
    )
    db.add(chat)
    db.commit()
    db.refresh(chat)
    return chat

@router.get("/chat/{session_id}", response_model=list[ChatMessageOut])
def get_messages(session_id: int, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    session = db.query(ChatSession).filter_by(id=session_id, user_id=user.id).first()
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    return db.query(ChatMessage).filter_by(session_id=session_id).order_by(ChatMessage.timestamp).all()
