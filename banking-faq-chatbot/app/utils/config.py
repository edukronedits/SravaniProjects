from pydantic import BaseSettings

class Settings(BaseSettings):
    vector_store_path: str = 'vector_store/index.faiss'
    llm_model: str = 'openai-gpt-4'

    class Config:
        env_file = '.env'

settings = Settings()
