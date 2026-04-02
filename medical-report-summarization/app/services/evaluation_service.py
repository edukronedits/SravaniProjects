def validate_summary(text: str, summary: str) -> float:
    if not text or not summary:
        return 0.0
    return min(1.0, len(summary) / (len(text) * 0.2))
