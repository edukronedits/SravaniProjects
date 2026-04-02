from app.services.evaluation_service import validate_summary

def evaluate(text, summary):
    return validate_summary(text, summary)
