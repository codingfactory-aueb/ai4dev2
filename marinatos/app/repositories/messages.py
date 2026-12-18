from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Message


class MessageRepository:

    def __init__(self, session: Session):
        self.session = session

    def get_by_conversation(self, conversation_id: int) -> list[Message]:
        query = (
            select(Message).where(Message.conversation_id == conversation_id).order_by(Message.created_at)
        )
        return list (self.session.scalars(query))

    def get_last_by_conversation(self, conversation_id: int, limit: int) -> list[Message]:
        query = (
            select(Message)
            .where(Message.conversation_id == conversation_id)
            .order_by(Message.created_at.desc())
            .limit(limit)
        )
        return list (reversed(self.session.scalars(query).all()))

    def release_connection(self) -> None:
        self.session.close()

    def create_many(self, messages: list[Message]) -> list[Message]:

        self.session.add_all(messages)
        self.session.commit()

        for message in messages:
            self.session.add(message)
        return messages
