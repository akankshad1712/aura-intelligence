
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    aura_api_key: str = "change-me"
    database_url: str = "sqlite:///./aura.db"
    model_dir: str = "./artifacts"
    knowledge_dir: str = "./knowledge"

    openai_api_key: str = ""
    openai_base_url: str = "https://openrouter.ai/api/v1"
    openai_model: str = "openrouter/free"

    log_level: str = "INFO"

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


settings = Settings()
