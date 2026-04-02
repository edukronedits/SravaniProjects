from pydantic import BaseSettings

class Settings(BaseSettings):
    model_name: str = 'openai-gpt-4'

    class Config:
        env_file = '../.env'

settings = Settings()
