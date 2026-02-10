import numpy as np
import pickle
import os
from typing import List, Tuple

class VectorStore:
    """
    A simple in-memory vector store for storing document embeddings and performing similarity search.
    Supports basic persistence via pickle.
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

    def save(self, directory: str):
        """
        Persists the vector store to disk.

        Args:
            directory: The directory path to save files into.
        """
        if not os.path.exists(directory):
            os.makedirs(directory)

        # Save documents
        with open(os.path.join(directory, "documents.pkl"), "wb") as f:
            pickle.dump(self.documents, f)

        # Save embeddings
        if self.embeddings is not None:
            np.save(os.path.join(directory, "embeddings.npy"), self.embeddings)

        print(f"Vector store saved to {directory}")

    def load(self, directory: str):
        """
        Loads the vector store from disk.

        Args:
            directory: The directory path to load files from.
        """
        doc_path = os.path.join(directory, "documents.pkl")
        emb_path = os.path.join(directory, "embeddings.npy")

        if not os.path.exists(doc_path) or not os.path.exists(emb_path):
            raise FileNotFoundError(f"Could not find vector store files in {directory}")

        with open(doc_path, "rb") as f:
            self.documents = pickle.load(f)

        self.embeddings = np.load(emb_path)
        print(f"Vector store loaded from {directory} ({len(self.documents)} docs)")
