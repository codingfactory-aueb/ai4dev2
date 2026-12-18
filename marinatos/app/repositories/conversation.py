from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.conversation import Conversation

class ConversationRepository:

    def __init__(self, session: Session) -> None:
        self.session = session

    def get_all(self) -> list[Conversation]:
        query = select(Conversation).order_by(Conversation.id.desc())
        return list(self.session.scalars(query))

    def get_by_id(self, conversation_id: int) -> Conversation | None:
        return self.session.get(Conversation, conversation_id)

    def create(self, conversation: Conversation) -> Conversation:
        self.session.add(conversation)
        self.session.commit()
        self.session.refresh(conversation)
        return conversation

    def delete(self, conversation: Conversation) -> None:
        self.session.delete(conversation)
        self.session.commit()