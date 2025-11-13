from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime
import uuid

class ChatMessage(BaseModel):
    role: str  # 'user' or 'assistant'
    content: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)

class ChatSession(BaseModel):
    session_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    messages: List[ChatMessage] = []
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

class ChatRequest(BaseModel):
    query: str
    session_id: Optional[str] = None

class LegalResponse(BaseModel):
    citation: str
    title: str
    court: str
    date: str
    description: str
    keyPoints: List[str] = []
    relatedCases: List[str] = []

class ChatResponse(BaseModel):
    response: LegalResponse
    session_id: str