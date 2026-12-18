from fastapi import APIRouter, HTTPException, status
from fastapi.responses import StreamingResponse

from app.api.deps import MessageServiceDep
from app.clients.llm import LLMError
from app.schemas.message import MessageRead, MessageCreate

router = APIRouter(prefix="/conversations", tags=["messages"])

@router.get("/{conversation_id}/messages", response_model=list[MessageRead])
def get_messages(conversation_id: int, service: MessageServiceDep):
    messages = service.get_messages(conversation_id)
    if messages is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Conversation not found")
    return messages

@router.post(
    "/{conversation_id}/messages",
    response_class=StreamingResponse,
    responses={
        200: {"content": {"text/plain": {}}, "description": "The answer, streamed as text"},
        404: {"description": "Conversation not found"},
        502: {"description": "The LLM service failed"},
    },
)
def send_message(conversation_id: int, data: MessageCreate, service: MessageServiceDep):
    try:
        stream = service.send_message(conversation_id, data)
    except LLMError as error:
        raise HTTPException(status_code=502, detail="LLM service error") from error

    if stream is None:
        raise HTTPException(status_code=404, detail="Conversation not found")

    return StreamingResponse(stream, media_type="text/plain")
