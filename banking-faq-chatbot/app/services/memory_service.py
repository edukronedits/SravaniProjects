from collections import defaultdict

class MemoryService:
    def __init__(self):
        self._store = defaultdict(list)

    def append(self, session_id: str, question: str):
        self._store[session_id].append({'question': question})

    def save_answer(self, session_id: str, question: str, answer: str):
        self._store[session_id][-1].update({'answer': answer})

    def get_history(self, session_id: str):
        return self._store.get(session_id, [])
