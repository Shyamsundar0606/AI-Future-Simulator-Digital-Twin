from functools import lru_cache
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "AI Future Simulator"
    api_prefix: str = "/api"
    database_url: str = "sqlite:///./future_simulator.db"
    secret_key: str = "change-me-in-local-env"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 60 * 24
    frontend_origin: str = "http://localhost:3000"
    ollama_url: str = "http://localhost:11434"
    ollama_model: str = "llama3.1:8b"

    class Config:
        env_file = ".env"
        case_sensitive = False


@lru_cache
def get_settings() -> Settings:
    return Settings()
