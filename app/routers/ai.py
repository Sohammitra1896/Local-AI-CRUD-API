
import logging
from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from pydantic import BaseModel, ConfigDict

from app.database import get_db
from app.models import AIConversation
from app.ollama_client import ask_ollama


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)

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
        logger.warning("Received an empty AI question")

        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )

    logger.info("Received an AI request")

    answer = ask_ollama(request.question)

    if answer.startswith("Error:"):
        logger.error("Ollama request failed: %s", answer)

        raise HTTPException(
            status_code=503,
            detail=answer
        )

    try:
        conversation = AIConversation(
            question=request.question,
            answer=answer
        )

        db.add(conversation)
        db.commit()
        db.refresh(conversation)

        logger.info(
            "AI conversation saved successfully with ID %s",
            conversation.id
        )

        return AIResponse(
            question=request.question,
            answer=answer
        )

    except SQLAlchemyError:
        db.rollback()
        logger.exception("Failed to save AI conversation")

        raise HTTPException(
            status_code=500,
            detail="Failed to save AI conversation"
        )


@router.get("/history", response_model=list[ConversationResponse])
def get_ai_history(db: Session = Depends(get_db)):

    try:
        conversations = (
            db.query(AIConversation)
            .order_by(AIConversation.id.desc())
            .all()
        )

        logger.info(
            "Retrieved %s AI conversations",
            len(conversations)
        )

        return conversations

    except SQLAlchemyError:
        logger.exception("Failed to retrieve AI conversation history")

        raise HTTPException(
            status_code=500,
            detail="Failed to retrieve conversation history"
        )


@router.delete("/history/{conversation_id}")
def delete_conversation(
    conversation_id: int,
    db: Session = Depends(get_db)
):

    try:
        conversation = (
            db.query(AIConversation)
            .filter(AIConversation.id == conversation_id)
            .first()
        )

        if not conversation:
            logger.warning(
                "Conversation ID %s was not found",
                conversation_id
            )

            raise HTTPException(
                status_code=404,
                detail="Conversation not found"
            )

        db.delete(conversation)
        db.commit()

        logger.info(
            "Deleted AI conversation with ID %s",
            conversation_id
        )

        return {
            "message": "Conversation deleted successfully",
            "id": conversation_id
        }

    except SQLAlchemyError:
        db.rollback()
        logger.exception(
            "Failed to delete AI conversation ID %s",
            conversation_id
        )

        raise HTTPException(
            status_code=500,
            detail="Failed to delete conversation"
        )
