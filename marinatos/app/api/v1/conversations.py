from fastapi import APIRouter, HTTPException, status

from app.api.deps import ConversationServiceDep
from app.schemas.conversation import ConversationCreate, ConversationRead

router = APIRouter(prefix="/conversations", tags=["conversations"])

@router.post("", response_model=ConversationRead, status_code=status.HTTP_201_CREATED)
def create_conversation(data: ConversationCreate, service: ConversationServiceDep):
    return service.create_conversation(data)

@router.get("", response_model=list[ConversationRead])
def get_conversations(service: ConversationServiceDep):
    return service.get_conversations()

@router.get("/{conversation_id}", response_model=ConversationRead)
def get_conversation(conversation_id: int, service: ConversationServiceDep):
    conversation = service.get_conversation(conversation_id)
    if conversation is None:
        raise HTTPException(status_code=404, detail="Conversation not found")
    return conversation

@router.delete("/{conversation_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_conversation(conversation_id: int, service: ConversationServiceDep):
    if not service.delete_conversation(conversation_id):
        raise HTTPException(status_code=404, detail="Conversation not found")