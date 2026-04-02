from app.services.nlp_service import nlp_service

class SummarizationService:
    def summarize(self, text: str) -> str:
        clean = nlp_service.normalize_text(text)
        sentences = [s.strip() for s in clean.split('.') if s.strip()]
        summary = ' '.join(sentences[:4])
        if not summary.endswith('.'):
            summary += '.'
        return summary

summarizer = SummarizationService()
