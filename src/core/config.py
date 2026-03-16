from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "Analytics API"
    DATA_PATH: str = 'data/'
    LOG_LEVEL: str = 'INFO'

    class Config:
        env_file = ".env"

    
settings = Settings()