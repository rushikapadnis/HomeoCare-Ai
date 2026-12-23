import uuid
from pydantic import BaseModel, Field, ConfigDict

class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=4000)
    conversation_id: uuid.UUID | None = None

class ChatResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    conversation_id: uuid.UUID
    answer: str
    safety_intervention: bool = False
    sources: list[str] = []
