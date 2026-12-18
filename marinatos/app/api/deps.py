from typing import Annotated

from fastapi import Depends
from sqlalchemy.orm import Session

from app.clients.llm import LLMClient
from app.core.database import get_session
from app.repositories.conversation import ConversationRepository
from app.repositories.messages import MessageRepository
from app.services.conversation import ConversationService

from app.services.message import MessageService

SessionDep= Annotated[Session, Depends(get_session)]

def get_conversation_service(session: SessionDep) -> ConversationService:
    return ConversationService(ConversationRepository(session))

ConversationServiceDep = Annotated[ConversationService, Depends(get_conversation_service)]

def get_message_service(session: SessionDep, conversation_service: ConversationServiceDep) -> MessageService:
    return MessageService(MessageRepository(session), conversation_service, LLMClient())

MessageServiceDep = Annotated[MessageService, Depends(get_message_service)]