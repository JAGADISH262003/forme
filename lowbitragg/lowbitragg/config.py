from dataclasses import dataclass
from typing import Optional

# Configuration constants
DEFAULT_MAX_CONTEXT_TOKENS = 1024
DEFAULT_RETRIEVER_BACKEND = "faiss"
DEFAULT_MODEL_TYPE = "bitnet"
DEFAULT_TOP_K = 5
EMBEDDING_DIM = 768
CHUNK_SIZE = 500

@dataclass
class LowBitConfig:
    """
    Configuration for the LowBitRAG system.
    """
    model_type: str = DEFAULT_MODEL_TYPE
    retriever_backend: str = DEFAULT_RETRIEVER_BACKEND
    max_context_tokens: int = DEFAULT_MAX_CONTEXT_TOKENS
    top_k: int = DEFAULT_TOP_K
    chunk_size: int = CHUNK_SIZE
    index_path: Optional[str] = "lowbit_index"

    def validate(self):
        """Validates configuration."""
        if self.model_type not in ["bitnet", "quantized"]:
            raise ValueError(f"Invalid model_type: {self.model_type}")
        if self.max_context_tokens < 100:
            raise ValueError("max_context_tokens must be at least 100")
