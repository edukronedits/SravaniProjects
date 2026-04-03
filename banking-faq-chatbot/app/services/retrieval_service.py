"""
Retrieval Service for fetching relevant FAQ context.

Uses vector search to find the most relevant FAQ entries for a given question.
"""

import logging
import os
from typing import List
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import joblib
from app.utils.logger import logger
from app.utils.config import settings

class RetrievalService:
    """
    Service for retrieving relevant FAQ context using vector search.
    """

    def __init__(self):
        self.index_path = settings.vector_store_path
        self.meta_path = os.path.join(os.path.dirname(self.index_path), "retrieval_meta.joblib")
        self.vectorizer: Optional[TfidfVectorizer] = None
        self.matrix = None
        self.documents: List[str] = []
        self._load_index()

    def _load_index(self):
        """Load the vector index from disk."""
        try:
            if os.path.exists(self.meta_path):
                data = joblib.load(self.meta_path)
                self.vectorizer = data['vectorizer']
                self.matrix = data['matrix']
                self.documents = data['documents']
                logger.info(f"Loaded index with {len(self.documents)} documents")
            else:
                logger.warning("No index found, retrieval will return empty results")
        except Exception as e:
            logger.error(f"Error loading index: {e}", exc_info=True)

    def retrieve(self, question: str, top_k: int = 3) -> List[str]:
        """
        Retrieve the most relevant FAQ entries for a question.

        Args:
            question: The user's question.
            top_k: Number of top results to return.

        Returns:
            List[str]: List of relevant FAQ snippets.
        """
        try:
            if self.vectorizer is None or self.matrix is None or not self.documents:
                logger.warning("Index not loaded, returning empty results")
                return []

            # Vectorize the question
            question_vec = self.vectorizer.transform([question])

            # Calculate similarities
            similarities = cosine_similarity(question_vec, self.matrix)[0]

            # Get top-k indices
            top_indices = similarities.argsort()[-top_k:][::-1]

            results = [self.documents[i] for i in top_indices]
            logger.info(f"Retrieved {len(results)} results for question: {question[:50]}...")
            return results

        except Exception as e:
            logger.error(f"Error during retrieval: {e}", exc_info=True)
            return []

    def index_documents(self, documents: List[str]):
        """
        Build and save the vector index for the given documents.

        Args:
            documents: List of FAQ documents to index.
        """
        try:
            self.vectorizer = TfidfVectorizer(stop_words='english', max_features=5000)
            self.matrix = self.vectorizer.fit_transform(documents)
            self.documents = documents

            # Save to disk
            data = {
                'vectorizer': self.vectorizer,
                'matrix': self.matrix,
                'documents': self.documents
            }
            joblib.dump(data, self.meta_path)
            logger.info(f"Indexed {len(documents)} documents")

        except Exception as e:
            logger.error(f"Error indexing documents: {e}", exc_info=True)
            raise
