from collections.abc import Iterator
from decimal import Decimal

import litellm
from pydantic import BaseModel

from app.core.config import settings

litellm.suppress_debug_info = True

class LLMError(Exception):
    """ LLM ERROR HANDLING"""

class LLMResult(BaseModel):
    content: str
    prompt_tokens: int | None
    completion_tokens: int | None
    cost: Decimal | None

class LLMStream:

    def __init__(self, response, messages: list[dict[str, str]]) -> None:
        self.response = response
        self.messages = messages
        self.result: LLMResult | None = None

    def __iter__(self) -> Iterator[str]:
        chunks = []
        try:
            for chunk in self.response:
                chunks.append(chunk)
                if chunk.choices and chunk.choices[0].delta.content:
                    yield chunk.choices[0].delta.content

            full = litellm.stream_chunk_builder(chunks, messages=self.messages)
        except Exception as error:
            raise LLMError(f"LLM stream failed: {error}") from error

        if full is None or not full.choices[0].message.content:
            raise LLMError("LLM returned an empty answer")

        self.result = LLMResult(
            content=full.choices[0].message.content,
            prompt_tokens=full.usage.prompt_tokens,
            completion_tokens=full.usage.completion_tokens,
            cost=self._cost(full)
        )

    @staticmethod
    def _cost(full_response) -> Decimal | None:
        """Το κόστος της κλήσης, από τον τιμοκατάλογο του LiteLLM."""
        try:
            cost = litellm.completion_cost(completion_response=full_response)

            return Decimal(str(cost))
        except Exception:
            return None

class LLMClient:
    def stream(self, model: str, messages: list[dict[str, str]]) -> LLMStream:
        try:
            response = litellm.completion(
                model=model,
                messages=messages,
                stream=True,
                api_key=settings.llm_api_key,
                api_base=settings.llm_api_base,
            )
        except Exception as error:
            raise LLMError(f"LLM call failed: {error}") from error
        return LLMStream(response, messages)
