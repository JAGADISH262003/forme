import time
from typing import List, Optional, Union

from .llm import BitNetLLM, QuantizedLLM, PromptManager
from .retrieval import Retriever, Reranker, QueryExpander
from .compression import ContextCompressor
from .response import RAGResponse
from .utils import timer, memory_tracker, setup_logger
from .config import LowBitConfig, DEFAULT_MODEL_TYPE, DEFAULT_RETRIEVER_BACKEND, DEFAULT_MAX_CONTEXT_TOKENS

logger = setup_logger("LowBitRAG")

class LowBitRAG:
    """
    Orchestrates the RAG pipeline for low-precision models.
    """

    def __init__(
        self,
        config: Optional[LowBitConfig] = None,
        model: str = DEFAULT_MODEL_TYPE,
        retriever: str = DEFAULT_RETRIEVER_BACKEND,
        max_context_tokens: int = DEFAULT_MAX_CONTEXT_TOKENS
    ):
        """
        Initializes the LowBitRAG system.

        Args:
            config: A LowBitConfig object. If provided, overrides other arguments.
            model: The type of low-bit model to use ('bitnet' or 'quantized').
            retriever: The retrieval backend ('faiss' or 'mock').
            max_context_tokens: Maximum tokens for the context window.
        """
        if config:
            self.config = config
        else:
            self.config = LowBitConfig(
                model_type=model,
                retriever_backend=retriever,
                max_context_tokens=max_context_tokens
            )

        self.config.validate()

        logger.info(f"Initializing LowBitRAG with model={self.config.model_type}")

        # Initialize LLM
        if self.config.model_type == "bitnet":
            self.llm = BitNetLLM()
        elif self.config.model_type == "quantized":
            self.llm = QuantizedLLM()
        else:
            raise ValueError(f"Unknown model type: {self.config.model_type}")

        # Initialize Retriever
        self.retriever = Retriever(backend=self.config.retriever_backend)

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
        logger.info(f"Adding documents from {path}...")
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

        logger.info(f"Processing query: '{question}' using strategy='{strategy}'")

        with timer() as t, memory_tracker() as m:
            # 1. Expand Query (Deep RAG)
            expanded_query = self.query_expander.expand(question)
            logger.debug(f"Expanded query: {expanded_query}")

            # 2. Retrieve documents using expanded query (get 2x candidates)
            initial_docs = self.retriever.retrieve(expanded_query, top_k=top_k * 2)
            logger.debug(f"Retrieved {len(initial_docs)} initial candidates")

            # 3. Rerank Documents against original question (precision)
            reranked_docs = self.reranker.rerank(question, initial_docs, top_k=top_k)

            # 4. Compress & Filter context
            context_str = self.compressor.compress(reranked_docs, self.config.max_context_tokens)

            # 5. Build Structured Prompt
            prompt = self.prompt_manager.build_bitnet_prompt(question, context_str, strategy=strategy)

            # 6. Call LLM
            logger.debug("Calling LLM for generation...")
            answer = self.llm.generate(prompt)

            # Capture metrics
            latency_val = t()
            memory_val = m()

        logger.info(f"Query complete. Latency: {latency_val:.2f}ms")

        # 7. Return RAGResponse
        return RAGResponse(
            answer=answer,
            sources=reranked_docs,
            latency_ms=latency_val,
            memory_mb=memory_val
        )
