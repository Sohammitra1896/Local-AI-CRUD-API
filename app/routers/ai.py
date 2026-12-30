from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel, ConfigDict
from datetime import datetime

from app.database import get_db
from app.models import AIConversation
from app.ollama_client import ask_ollama

router = APIRouter(prefix="/ai", tags=["Local AI"])


class AIRequest(BaseModel):
    question: str


class AIResponse(BaseModel):
    question: str
    answer: str


class ConversationResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    question: str
    answer: str
    created_at: datetime


@router.post("/ask", response_model=AIResponse)
def ask_ai(request: AIRequest, db: Session = Depends(get_db)):

    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )

    answer = ask_ollama(request.question)

    if answer.startswith("Error:"):
        raise HTTPException(
            status_code=503,
            detail=answer
        )

    conversation = AIConversation(
        question=request.question,
        answer=answer
    )

    db.add(conversation)
    db.commit()
    db.refresh(conversation)

    return AIResponse(
        question=request.question,
        answer=answer
    )


@router.get("/history", response_model=list[ConversationResponse])
def get_ai_history(db: Session = Depends(get_db)):

    conversations = (
        db.query(AIConversation)
        .order_by(AIConversation.id.desc())
        .all()
    )

    return conversations


@router.delete("/history/{conversation_id}")
def delete_conversation(
    conversation_id: int,
    db: Session = Depends(get_db)
):

    conversation = (
        db.query(AIConversation)
        .filter(AIConversation.id == conversation_id)
        .first()
    )

    if not conversation:
        raise HTTPException(
            status_code=404,
            detail="Conversation not found"
        )

    db.delete(conversation)
    db.commit()

    return {
        "message": "Conversation deleted successfully",
        "id": conversation_id
    }
