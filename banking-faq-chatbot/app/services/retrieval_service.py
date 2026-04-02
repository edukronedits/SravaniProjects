import os, joblib
from typing import List
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from app.utils.config import settings

class RetrievalService:
    def __init__(self):
        self.index_path = settings.vector_store_path
        self.index_meta = 'vector_store/retrieval_meta.joblib'
        self.vectorizer = None
        self.matrix = None
        self.documents = []
        self._load_index()

    def _load_index(self):
        if os.path.exists(self.index_meta):
            data = joblib.load(self.index_meta)
            self.vectorizer = data['vectorizer']
            self.matrix = data['matrix']
            self.documents = data['documents']

    def retrieve(self, question: str, top_k: int = 3) -> List[str]:
        if self.vectorizer is None or self.matrix is None or not self.documents:
            return ['No embeddings available. Build the index first.']

        q_vec = self.vectorizer.transform([question])
        scores = cosine_similarity(q_vec, self.matrix)[0]
        ranked = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)[:top_k]
        return [self.documents[i] for i in ranked]

    def index_faq(self, documents: List[str]):
        self.vectorizer = TfidfVectorizer(stop_words='english', max_features=5000)
        self.matrix = self.vectorizer.fit_transform(documents)
        self.documents = documents
        joblib.dump({'vectorizer': self.vectorizer, 'matrix': self.matrix, 'documents': self.documents}, self.index_meta)
        return len(documents)
