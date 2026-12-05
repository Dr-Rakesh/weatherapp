from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "OpenWeather Dashboard"
    DEBUG: bool = True

settings = Settings()
