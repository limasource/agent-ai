from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime


class MessageSchema(BaseModel):
    id: str
    role: str
    content: str
    created_at: datetime
    
    class Config:
        from_attributes = True


class ChatRequest(BaseModel):
    message: str
    session_id: Optional[str] = None


class ChatResponse(BaseModel):
    session_id: str
    reply: str
    messages: List[MessageSchema]

