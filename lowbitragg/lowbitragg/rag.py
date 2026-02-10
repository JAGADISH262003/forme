import time
from typing import List, Optional

from .llm import BitNetLLM, QuantizedLLM
from .retrieval import Retriever, Reranker
from .compression import ContextCompressor
from .response import RAGResponse
from .utils import timer, memory_tracker
from .config import DEFAULT_MAX_CONTEXT_TOKENS, DEFAULT_MODEL_TYPE, DEFAULT_RETRIEVER_BACKEND

class LowBitRAG:
    """
    Orchestrates the RAG pipeline for low-precision models.
    """

    def __init__(
        self,
        model: str = DEFAULT_MODEL_TYPE,
        retriever: str = DEFAULT_RETRIEVER_BACKEND,
        max_context_tokens: int = DEFAULT_MAX_CONTEXT_TOKENS
    ):
        """
        Initializes the LowBitRAG system.

        Args:
            model: The type of low-bit model to use ('bitnet' or 'quantized').
            retriever: The retrieval backend ('faiss' or 'mock').
            max_context_tokens: Maximum tokens for the context window.
        """
        self.model_type = model
        self.max_context_tokens = max_context_tokens

        # Initialize LLM
        if model == "bitnet":
            self.llm = BitNetLLM()
        elif model == "quantized":
            self.llm = QuantizedLLM()
        else:
            raise ValueError(f"Unknown model type: {model}")

        # Initialize Retriever
        self.retriever = Retriever(backend=retriever)

        # Initialize Reranker
        self.reranker = Reranker()

        # Initialize Compressor
        self.compressor = ContextCompressor()

    def add_documents(self, path: str):
        """
        Indexes documents from the specified path.

        Args:
            path: Path to the directory containing documents.
        """
        self.retriever.index(path)

    def query(self, question: str, top_k: int = 5) -> RAGResponse:
        """
        Queries the RAG system.

        Args:
            question: The user's question.
            top_k: Number of documents to retrieve.

        Returns:
            A RAGResponse object containing the answer and sources.
        """
        latency_val = 0
        memory_val = 0

        with timer() as t, memory_tracker() as m:
            # 1. Retrieve documents (Initial Fetch: get 2x top_k for reranking)
            initial_docs = self.retriever.retrieve(question, top_k=top_k * 2)

            # 2. Rerank Documents
            reranked_docs = self.reranker.rerank(question, initial_docs, top_k=top_k)

            # 3. Compress context
            context_str = self.compressor.compress(reranked_docs, self.max_context_tokens)

            # 4. Build prompt
            prompt = self._build_prompt(question, context_str)

            # 5. Call LLM
            answer = self.llm.generate(prompt)

            # Capture metrics
            latency_val = t()
            memory_val = m()

        # 6. Return RAGResponse
        return RAGResponse(
            answer=answer,
            sources=reranked_docs,
            latency_ms=latency_val,
            memory_mb=memory_val
        )

    def _build_prompt(self, question: str, context: str) -> str:
        """
        Constructs the prompt from question and context.
        """
        return f"Context:\n{context}\n\nQuestion: {question}\n\nAnswer:"
