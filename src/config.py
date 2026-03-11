from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    env: str = "development"
    model_config = {"env_file": ".env"}


settings = Settings()
