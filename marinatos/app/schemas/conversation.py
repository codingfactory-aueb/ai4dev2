from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

class ConversationCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    title: str = Field(min_length=1, max_length=200, examples=["Ερωτήσεις για το FastAPI"])

class ConversationRead(ConversationCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
    model: str
    created_at: datetime