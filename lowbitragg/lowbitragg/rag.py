import time
from typing import List, Optional

from .llm import BitNetLLM, QuantizedLLM
from .retrieval import Retriever
from .compression import ContextCompressor
from .response import RAGResponse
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
        start_time = time.time()

        # 1. Retrieve documents
        # Note: retrieve returns List[str] (chunks)
        retrieved_docs = self.retriever.retrieve(question, top_k=top_k)

        # 2. Compress context
        # Compress returns a single string
        context_str = self.compressor.compress(retrieved_docs, self.max_context_tokens)

        # 3. Build prompt
        prompt = self._build_prompt(question, context_str)

        # 4. Call LLM
        answer = self.llm.generate(prompt)

        # Calculate latency
        latency_ms = (time.time() - start_time) * 1000

        # 5. Return RAGResponse
        return RAGResponse(
            answer=answer,
            sources=retrieved_docs,
            latency_ms=latency_ms
        )

    def _build_prompt(self, question: str, context: str) -> str:
        """
        Constructs the prompt from question and context.
        """
        return f"Context:\n{context}\n\nQuestion: {question}\n\nAnswer:"
