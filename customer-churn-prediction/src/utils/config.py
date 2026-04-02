from pydantic import BaseSettings

class Settings(BaseSettings):
    data_path: str = 'data/raw'
    model_path: str = 'artifacts/models/churn_model.pkl'

settings = Settings()
