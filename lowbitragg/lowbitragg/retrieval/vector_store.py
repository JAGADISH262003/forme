import numpy as np
from typing import List, Tuple

class VectorStore:
    """
    A simple in-memory vector store for storing document embeddings and performing similarity search.
    """
    def __init__(self):
        self.documents = []
        self.embeddings = None

    def add(self, documents: List[str], embeddings: np.ndarray):
        """
        Adds documents and their corresponding embeddings to the store.

        Args:
            documents: List of document strings.
            embeddings: Numpy array of embeddings with shape (num_docs, embedding_dim).
        """
        self.documents.extend(documents)
        if self.embeddings is None:
            self.embeddings = embeddings
        else:
            self.embeddings = np.vstack([self.embeddings, embeddings])

    def search(self, query_embedding: np.ndarray, top_k: int = 5) -> List[Tuple[str, float]]:
        """
        Searches for the most similar documents to the query embedding.

        Args:
            query_embedding: Numpy array of the query embedding.
            top_k: Number of top results to return.

        Returns:
            List of tuples (document, score).
        """
        if self.embeddings is None or len(self.documents) == 0:
            return []

        # Simple cosine similarity
        # Normalize embeddings to unit length for cosine similarity
        norm_embeddings = self.embeddings / np.linalg.norm(self.embeddings, axis=1, keepdims=True)
        norm_query = query_embedding / np.linalg.norm(query_embedding)

        # Compute cosine similarity
        scores = np.dot(norm_embeddings, norm_query)

        # Get top-k indices
        top_k_indices = np.argsort(scores)[::-1][:top_k]

        results = []
        for idx in top_k_indices:
            results.append((self.documents[idx], float(scores[idx])))

        return results
