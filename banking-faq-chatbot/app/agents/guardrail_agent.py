class GuardrailAgent:
    @staticmethod
    def evaluate(answer: str) -> bool:
        # simple safety check
        return 'forbidden' not in answer.lower()
