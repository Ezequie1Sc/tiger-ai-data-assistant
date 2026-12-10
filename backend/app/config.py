from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_env: str = "development"
    demo_mode: bool = True
    database_url: str = ""
    database_pool_size: int = 5
    database_timeout_seconds: int = 10
    cors_origins: str = "http://localhost:4200,http://127.0.0.1:4200"
    ai_provider: str = "demo"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
