import uuid
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.db.models import Conversation, Message
from app.schemas.chat import ChatRequest, ChatResponse
from app.services.chat_service import answer_user
from app.services.safety import check_safety

router = APIRouter()

@router.post("/chat", response_model=ChatResponse)
def chat(payload: ChatRequest, db: Session = Depends(get_db)):
    if len(payload.message) > 4000:
        raise HTTPException(status_code=413, detail="Message is too long.")

    conversation = None
    if payload.conversation_id:
        try:
            conversation_id = uuid.UUID(str(payload.conversation_id))
        except ValueError:
            raise HTTPException(status_code=400, detail="Invalid conversation_id.")
        conversation = db.get(Conversation, conversation_id)
        if conversation is None:
            raise HTTPException(status_code=404, detail="Conversation not found.")
    else:
        conversation = Conversation()
        db.add(conversation)
        db.commit()
        db.refresh(conversation)

    safety = check_safety(payload.message)
    if safety:
        answer = safety
    else:
        history_rows = (
            db.query(Message)
            .filter(Message.conversation_id == conversation.id)
            .order_by(Message.created_at.desc())
            .limit(12)
            .all()
        )
        history = [{"role": m.role, "content": m.content} for m in reversed(history_rows)]
        answer = answer_user(payload.message, history)

    db.add_all([
        Message(conversation_id=conversation.id, role="user", content=payload.message),
        Message(conversation_id=conversation.id, role="assistant", content=answer),
    ])
    db.commit()
    return ChatResponse(conversation_id=conversation.id, answer=answer, safety_intervention=bool(safety))
