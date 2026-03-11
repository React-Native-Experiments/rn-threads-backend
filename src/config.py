from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    env: str = "development"

    jwt_secret: str = "change-me-in-production"
    jwt_algorithm: str = "HS256"
    jwt_expire_minutes: int = 60

    model_config = {"env_file": ".env"}


settings = Settings()
