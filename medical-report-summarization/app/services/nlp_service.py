import re

class NLPService:
    def normalize_text(self, text: str) -> str:
        return re.sub(r'\s+', ' ', text).strip()

nlp_service = NLPService()
