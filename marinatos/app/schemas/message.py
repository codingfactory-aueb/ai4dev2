from datetime import datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_serializer


class MessageCreate(BaseModel):
    """Τι στέλνει ο client όταν γράφει μήνυμα στο μοντέλο (body του POST)."""

    model_config = ConfigDict(str_strip_whitespace=True)

    content: str = Field(
        min_length=1, max_length=4000, examples=["Εξήγησε σε δύο προτάσεις τι είναι το FastAPI."]
    )


class MessageRead(BaseModel):
    """Τι επιστρέφει το API για ένα μήνυμα."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    conversation_id: int

    role: Literal["user", "assistant"]

    content: str

    prompt_tokens: int | None
    completion_tokens: int | None
    cost: Decimal | None

    created_at: datetime

    @field_serializer("cost")
    def serialize_cost(self, cost: Decimal | None) -> str | None:
        """Γράφει το κόστος πάντα με κανονικά δεκαδικά.
        """
        return None if cost is None else format(cost, "f")
