from app.core.config import settings
from app.models.conversation import Conversation
from app.repositories.conversation import ConversationRepository
from app.schemas.conversation import ConversationCreate, ConversationRead

class ConversationService:
    def __init__(self, repository: ConversationRepository) -> None:
        self.repository = repository

    def get_conversations(self) -> list[ConversationRead]:
        conversations = self.repository.get_all()
        return [ConversationRead.model_validate(c) for c in conversations]

    def get_conversation(self, conversation_id: int) -> ConversationRead | None:
        conversation = self.repository.get_by_id(conversation_id)
        if conversation is None:
            return None
        return ConversationRead.model_validate(conversation)

    def create_conversation(self, data: ConversationCreate) -> ConversationRead:
        conversation = Conversation(title=data.title, model=settings.llm_model)
        conversation = self.repository.create(conversation)
        return ConversationRead.model_validate(conversation)

    def delete_conversation(self, conversation_id: int) -> bool:
        conversation = self.repository.get_by_id(conversation_id)
        if conversation is None:
            return False
        self.repository.delete(conversation)
        return True