import numpy as np
from typing import List, Tuple

class Reranker:
    """
    Simulates a reranking step using hybrid scoring (Embedding + Keyword Density).
    """

    def rerank(self, query: str, documents: List[str], top_k: int) -> List[str]:
        """
        Reranks documents based on keyword overlap with the query.

        Args:
            query: The original query.
            documents: List of retrieved document chunks.
            top_k: Number of documents to return after reranking.

        Returns:
            List of reranked document chunks.
        """
        if not documents:
            return []

        query_words = set(query.lower().split())
        scores = []

        for doc in documents:
            doc_lower = doc.lower()
            # Simple keyword density score
            score = 0
            for word in query_words:
                score += doc_lower.count(word)

            # Normalize by document length to avoid favoring just long docs
            if len(doc) > 0:
                score /= (len(doc.split()) + 1)

            scores.append(score)

        # Sort by score descending
        # We use a stable sort to keep original order if scores are tied (which often happens with 0)
        # But wait, python sort is stable. We want higher score first.

        # Combine docs and scores
        doc_scores = list(zip(documents, scores))
        doc_scores.sort(key=lambda x: x[1], reverse=True)

        # Return top_k
        return [doc for doc, score in doc_scores[:top_k]]
