import os
import glob
import numpy as np
import zlib
from typing import List
from .vector_store import VectorStore

class Retriever:
    """
    Retriever class responsible for loading documents, chunking text, generating embeddings,
    and retrieving relevant chunks.
    """
    def __init__(self, backend: str = "faiss"):
        """
        Initializes the Retriever.

        Args:
            backend: The vector store backend to use. Currently supports 'mock' (simple numpy).
        """
        self.backend = backend
        self.vector_store = VectorStore()
        self.embedding_dim = 768  # Standard embedding dimension

    def _mock_embed(self, texts: List[str]) -> np.ndarray:
        """
        Generates mock embeddings for a list of texts.
        This uses a deterministic hash-based approach to generate consistent mock vectors.
        """
        embeddings = []
        for text in texts:
            # Deterministic seed based on text content
            # Use zlib.adler32 for a consistent hash across runs, modulo 2**32-1
            seed = zlib.adler32(text.encode('utf-8')) & 0xffffffff

            # Create a local random state to avoid affecting global state
            rng = np.random.RandomState(seed)

            # Generate a random vector normalized to unit length
            vec = rng.randn(self.embedding_dim)
            norm = np.linalg.norm(vec)
            if norm > 0:
                vec /= norm
            embeddings.append(vec)
        return np.array(embeddings)

    def _chunk_text(self, text: str, chunk_size: int = 500) -> List[str]:
        """
        Splits text into chunks of specified size (approximate characters).
        """
        words = text.split()
        chunks = []
        current_chunk = []
        current_length = 0

        for word in words:
            current_chunk.append(word)
            current_length += len(word) + 1  # +1 for space
            if current_length >= chunk_size:
                chunks.append(" ".join(current_chunk))
                current_chunk = []
                current_length = 0

        if current_chunk:
            chunks.append(" ".join(current_chunk))

        return chunks

    def index(self, path: str):
        """
        Loads documents from the specified directory path, chunks them, and stores their embeddings.

        Args:
            path: Directory path containing text files.
        """
        if not os.path.exists(path):
            # If path doesn't exist, we just log and return, or raise error?
            # User might pass relative path.
            print(f"Warning: Directory not found: {path}")
            return

        documents = []
        # Support common text file extensions
        files = glob.glob(os.path.join(path, "*.txt")) + \
                glob.glob(os.path.join(path, "*.md"))

        if not files:
            print(f"No text files found in {path}")
            return

        for file_path in files:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    text = f.read()
                    chunks = self._chunk_text(text)
                    documents.extend(chunks)
            except Exception as e:
                print(f"Error reading file {file_path}: {e}")

        if not documents:
            print(f"No content found in documents in {path}")
            return

        embeddings = self._mock_embed(documents)
        self.vector_store.add(documents, embeddings)
        print(f"Indexed {len(documents)} chunks from {len(files)} files.")

    def retrieve(self, query: str, top_k: int = 5) -> List[str]:
        """
        Retrieves the top-k most relevant document chunks for the given query.

        Args:
            query: The search query string.
            top_k: Number of chunks to retrieve.

        Returns:
            List of relevant document chunks.
        """
        if not self.vector_store.documents:
            return []

        query_embedding = self._mock_embed([query])[0]
        # Use query_embedding.reshape(1, -1) if search expects 2D, but search implementation handles dot product correctly with broadcasting or we might need to adjust.
        # VectorStore.search takes 1D query_embedding.

        results = self.vector_store.search(query_embedding, top_k=top_k)

        # Extract just the text from the results
        return [doc for doc, score in results]

    def save_index(self, path: str):
        """
        Persists the index to disk.
        """
        self.vector_store.save(path)

    def load_index(self, path: str):
        """
        Loads the index from disk.
        """
        self.vector_store.load(path)
