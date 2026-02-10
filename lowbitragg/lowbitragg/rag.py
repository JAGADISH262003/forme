import time
from typing import List, Optional

from .llm import BitNetLLM, QuantizedLLM, PromptManager
from .retrieval import Retriever, Reranker, QueryExpander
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

        # Initialize Query Expander (using the same LLM)
        self.query_expander = QueryExpander(self.llm)

        # Initialize Compressor (with noise filtering enabled)
        self.compressor = ContextCompressor(filter_noise=True)

        # Initialize Prompt Manager
        self.prompt_manager = PromptManager()

    def add_documents(self, path: str):
        """
        Indexes documents from the specified path.

        Args:
            path: Path to the directory containing documents.
        """
        self.retriever.index(path)

    def query(self, question: str, top_k: int = 5, strategy: str = "direct") -> RAGResponse:
        """
        Queries the RAG system.

        Args:
            question: The user's question.
            top_k: Number of documents to retrieve.
            strategy: Prompting strategy ('direct', 'cot', 'few_shot').

        Returns:
            A RAGResponse object containing the answer and sources.
        """
        latency_val = 0
        memory_val = 0

        with timer() as t, memory_tracker() as m:
            # 1. Expand Query (Deep RAG)
            expanded_query = self.query_expander.expand(question)

            # 2. Retrieve documents using expanded query (get 2x candidates)
            initial_docs = self.retriever.retrieve(expanded_query, top_k=top_k * 2)

            # 3. Rerank Documents against original question (precision)
            reranked_docs = self.reranker.rerank(question, initial_docs, top_k=top_k)

            # 4. Compress & Filter context
            context_str = self.compressor.compress(reranked_docs, self.max_context_tokens)

            # 5. Build Structured Prompt
            prompt = self.prompt_manager.build_bitnet_prompt(question, context_str, strategy=strategy)

            # 6. Call LLM
            answer = self.llm.generate(prompt)

            # Capture metrics
            latency_val = t()
            memory_val = m()

        # 7. Return RAGResponse
        return RAGResponse(
            answer=answer,
            sources=reranked_docs,
            latency_ms=latency_val,
            memory_mb=memory_val
        )
