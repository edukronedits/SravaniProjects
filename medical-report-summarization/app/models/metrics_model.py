from pydantic import BaseModel

class Metrics(BaseModel):
    rouge_score: float
    bleu_score: float
    clinical_accuracy: float
