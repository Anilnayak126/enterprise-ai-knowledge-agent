from pydantic_settings import BaseSettings, SettingsConfigDict

from pydantic import SecretStr

class Settings(BaseSettings):
    DATABASE_URL: str

    GROQ_API_KEY: SecretStr | None = None

    GROQ_MODEL: str = "openai/gpt-oss-120b"

    LLM_PROVIDER: str = "groq"

    model_config = SettingsConfigDict( 
        env_file=".env",
        env_file_encoding='utf-8',
        extra='ignore'
    )

settings = Settings()
