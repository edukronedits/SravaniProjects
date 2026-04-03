"""
Vector Service for Agentic Business Intelligence System.

Handles vector operations for similarity search and embeddings.
"""

import logging
import numpy as np
from typing import List, Dict, Optional, Any
from app.utils.logger import logger

class VectorService:
    """
    Service for vector operations and similarity search.
    """

    def __init__(self):
        self.embedding_dimension = 384  # Dimension for sentence embeddings
        self.index = {}  # Simple in-memory index
        self.documents = []

    async def generate_embedding(self, text: str) -> List[float]:
        """
        Generate vector embedding for text.

        Args:
            text: Input text.

        Returns:
            List of float values representing the embedding.
        """
        try:
            # In production, use actual embedding model (e.g., SentenceTransformer)
            # For now, generate random embedding
            np.random.seed(hash(text) % 2**32)
            embedding = np.random.normal(0, 1, self.embedding_dimension).tolist()

            logger.debug(f"Generated embedding for text of length {len(text)}")
            return embedding

        except Exception as e:
            logger.error(f"Error generating embedding: {e}", exc_info=True)
            return [0.0] * self.embedding_dimension

    async def similarity_search(self, query_embedding: List[float], 
                              top_k: int = 5) -> List[Dict[str, Any]]:
        """
        Perform similarity search using vector embeddings.

        Args:
            query_embedding: Query embedding vector.
            top_k: Number of top results to return.

        Returns:
            List of similar documents with scores.
        """
        try:
            results = []

            for doc_id, doc_embedding in self.index.items():
                similarity = self._cosine_similarity(query_embedding, doc_embedding)
                results.append({
                    'doc_id': doc_id,
                    'similarity': similarity,
                    'document': self.documents[doc_id] if doc_id < len(self.documents) else {}
                })

            # Sort by similarity and return top_k
            results.sort(key=lambda x: x['similarity'], reverse=True)
            top_results = results[:top_k]

            logger.info(f"Similarity search returned {len(top_results)} results")
            return top_results

        except Exception as e:
            logger.error(f"Error performing similarity search: {e}", exc_info=True)
            return []

    def add_document(self, document: Dict[str, Any], embedding: List[float]):
        """
        Add a document to the vector index.

        Args:
            document: Document data.
            embedding: Document embedding vector.
        """
        try:
            doc_id = len(self.documents)
            self.documents.append(document)
            self.index[doc_id] = embedding

            logger.debug(f"Added document {doc_id} to vector index")

        except Exception as e:
            logger.error(f"Error adding document to index: {e}", exc_info=True)

    async def search_similar_documents(self, query: str, top_k: int = 5) -> List[Dict[str, Any]]:
        """
        Search for documents similar to the query.

        Args:
            query: Search query.
            top_k: Number of results to return.

        Returns:
            List of similar documents.
        """
        try:
            # Generate embedding for query
            query_embedding = await self.generate_embedding(query)

            # Perform similarity search
            results = await self.similarity_search(query_embedding, top_k)

            return results

        except Exception as e:
            logger.error(f"Error searching similar documents: {e}", exc_info=True)
            return []

    def _cosine_similarity(self, vec1: List[float], vec2: List[float]) -> float:
        """
        Calculate cosine similarity between two vectors.

        Args:
            vec1: First vector.
            vec2: Second vector.

        Returns:
            float: Cosine similarity score.
        """
        try:
            # Convert to numpy arrays
            v1 = np.array(vec1)
            v2 = np.array(vec2)

            # Calculate cosine similarity
            dot_product = np.dot(v1, v2)
            norm1 = np.linalg.norm(v1)
            norm2 = np.linalg.norm(v2)

            if norm1 == 0 or norm2 == 0:
                return 0.0

            similarity = dot_product / (norm1 * norm2)
            return float(similarity)

        except Exception as e:
            logger.error(f"Error calculating cosine similarity: {e}", exc_info=True)
            return 0.0

    def get_index_stats(self) -> Dict[str, Any]:
        """
        Get statistics about the vector index.

        Returns:
            Dict with index statistics.
        """
        try:
            return {
                'total_documents': len(self.documents),
                'embedding_dimension': self.embedding_dimension,
                'index_size': len(self.index)
            }
        except Exception as e:
            logger.error(f"Error getting index stats: {e}", exc_info=True)
            return {}

    async def batch_generate_embeddings(self, texts: List[str]) -> List[List[float]]:
        """
        Generate embeddings for multiple texts.

        Args:
            texts: List of text strings.

        Returns:
            List of embedding vectors.
        """
        try:
            embeddings = []
            for text in texts:
                embedding = await self.generate_embedding(text)
                embeddings.append(embedding)

            logger.info(f"Generated embeddings for {len(texts)} texts")
            return embeddings

        except Exception as e:
            logger.error(f"Error in batch embedding generation: {e}", exc_info=True)
            return []

    def clear_index(self):
        """
        Clear the vector index.
        """
        try:
            self.index.clear()
            self.documents.clear()
            logger.info("Vector index cleared")

        except Exception as e:
            logger.error(f"Error clearing index: {e}", exc_info=True)

# Global vector service instance
vector_service = VectorService()
