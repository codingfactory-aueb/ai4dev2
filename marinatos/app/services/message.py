from collections.abc import Iterator

from app.clients.llm import LLMClient, LLMStream
from app.core.config import Settings, settings
from app.models import Message
from app.repositories.messages import MessageRepository
from app.schemas.message import MessageRead, MessageCreate
from app.services.conversation import ConversationService

SYSTEM_PROMPT= "Είσαι ένας φιλικός οδηγός. Απαντάς στα ελληνικά, σύντομα και καθαρά"

class MessageService:
    def __init__(
            self,
            repository: MessageRepository,
            conversation_service: ConversationService,
            llm_client: LLMClient,
            ) -> None:
        self.repository = repository
        self.conversation_service = conversation_service
        self.llm_client = llm_client

    def get_messages(self, conversation_id: int) -> list[MessageRead] | None :
        if self.conversation_service.get_conversation(conversation_id) is None:
            return None
        messages = self.repository.get_by_conversation(conversation_id)
        return [MessageRead.model_validate(message) for message in messages]

    def send_message(self, conversation_id: int, data: MessageCreate) -> Iterator[str] | None:

        conversation = self.conversation_service.get_conversation(conversation_id)
        if conversation is None:
            return None

        history = self.repository.get_last_by_conversation(
            conversation.id, settings.llm_max_history_messages)

        llm_messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        llm_messages += [{"role": m.role, "content": m.content} for m in history]
        llm_messages += [{"role": "user", "content": data.content}]

        self.repository.release_connection()

        stream = self.llm_client.stream(conversation.model, llm_messages)
        return self._stream_and_save(conversation_id, data.content, stream)

    def _stream_and_save(
            self, conversation_id: int, user_content: str, stream: LLMStream
    ) -> Iterator[str]:
        yield from stream

        result = stream.result
        user_message = Message(
            conversation_id=conversation_id,
            role="user",
            content=user_content
        )
        assistant_message = Message(
            conversation_id=conversation_id,
            role="assistant",
            content=result.content,
            prompt_tokens=result.prompt_tokens,
            completion_tokens=result.completion_tokens,
            cost=result.cost
        )

        self.repository.create_many([user_message, assistant_message])

