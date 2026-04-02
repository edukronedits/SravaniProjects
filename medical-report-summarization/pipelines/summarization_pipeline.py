from app.services.summarization_service import summarizer

def run_summarization(text):
    return summarizer.summarize(text)
