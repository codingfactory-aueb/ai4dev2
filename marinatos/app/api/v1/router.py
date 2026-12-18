
from fastapi import APIRouter

from app.api.v1 import conversations, messages

api_router = APIRouter(prefix="/api/v1")

api_router.include_router(conversations.router)

api_router.include_router(messages.router)