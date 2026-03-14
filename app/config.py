from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "Gabriel"
    anthropic_api_key: str = ""

    model_config = {"env_file": ".env"}


settings = Settings()
