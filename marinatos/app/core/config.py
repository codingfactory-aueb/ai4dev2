from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):

    model_config = SettingsConfigDict(env_file=".env")

    database_url: str

    llm_model: str = Field(min_length=1)

    llm_api_key: str | None = None

    llm_api_base: str | None = None

    llm_max_history_messages: int = Field(default=20, ge=2, multiple_of=2)

settings = Settings()