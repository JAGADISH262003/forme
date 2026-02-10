from typing import List, Optional

class RAGResponse:
    """
    Response object for LowBitRAG queries.
    """
    def __init__(
        self,
        answer: str,
        sources: List[str],
        latency_ms: Optional[float] = None,
        memory_mb: Optional[float] = None
    ):
        self.answer = answer
        self.sources = sources
        self.latency_ms = latency_ms
        self.memory_mb = memory_mb

    def __repr__(self):
        return f"<RAGResponse answer='{self.answer[:50]}...' sources={len(self.sources)}>"
