from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.db.models import ChatSession, Message
from app.schemas.chat import ChatRequest, ChatResponse, MessageSchema
from app.agents.base_agent import agent
from typing import List

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest, db: Session = Depends(get_db)):
    session_id = request.session_id
    
    if not session_id:
        new_session = ChatSession()
        db.add(new_session)
        db.commit()
        db.refresh(new_session)
        session_id = new_session.id
    
    session = db.query(ChatSession).filter(ChatSession.id == session_id).first()
    if not session:
        new_session = ChatSession(id=session_id)
        db.add(new_session)
        db.commit()
        session = new_session
    
    user_msg = Message(
        session_id=session_id,
        role="user",
        content=request.message
    )
    db.add(user_msg)
    db.commit()
    
    history = db.query(Message).filter(
        Message.session_id == session_id
    ).order_by(Message.created_at).all()
    
    history_dicts = [{"role": msg.role, "content": msg.content} for msg in history[:-1]]
    
    reply = await agent.generate_response(history_dicts, request.message)
    
    assistant_msg = Message(
        session_id=session_id,
        role="assistant",
        content=reply
    )
    db.add(assistant_msg)
    db.commit()
    
    all_messages = db.query(Message).filter(
        Message.session_id == session_id
    ).order_by(Message.created_at).all()
    
    return ChatResponse(
        session_id=session_id,
        reply=reply,
        messages=[MessageSchema.from_orm(msg) for msg in all_messages]
    )

