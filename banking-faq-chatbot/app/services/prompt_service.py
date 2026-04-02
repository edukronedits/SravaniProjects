class PromptService:
    @staticmethod
    def format_faq_prompt(question: str, context: str) -> str:
        with open('app/prompts/faq_prompt.txt', 'r', encoding='utf-8') as f:
            template = f.read()
        return template.replace('{question}', question).replace('{context}', context)
