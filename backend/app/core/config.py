from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "Suplement Optimizer API"
    mongodb_url: str
    db_name: str = "suplement_optimizer"

    class Config:
        env_file = ".env"


settings = Settings()