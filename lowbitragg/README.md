# LowBitRAG

> **LowBitRAG is a resource-aware wrapper that enables efficient Retrieval-Augmented Generation using low-precision language models.**

LowBitRAG is a Python library built to bridge the gap between resource-constrained environments (using low-bit models like BitNet or 4-bit quantized LLMs) and high-quality generation via Retrieval-Augmented Generation (RAG).

## 📌 What is LowBitRAG?

“LowBitRAG is a system-level wrapper designed to evaluate and enable Retrieval-Augmented Generation for low-precision language models such as BitNet or quantized LLMs.”

It provides a clean, modular API to ingest documents, index them, retrieve relevant context, and compress that context to fit the often limited context windows and processing capabilities of low-precision models.

## 🚀 Why Low-Bit Models Need RAG

Low-precision models (e.g., 1.58-bit BitNet, 4-bit quantized LLaMA) are extremely efficient but often suffer from:
1.  **Limited Knowledge Capacity**: Reduced parameters mean less world knowledge stored in weights.
2.  **Context Sensitivity**: They may struggle with long, noisy contexts.

LowBitRAG solves this by:
*   **Enforcing Retrieval-First**: Offloading knowledge storage to a vector index.
*   **Context Compression**: Filtering and summarizing retrieved documents to provide the "densest" possible context to the model.
*   **Abstraction**: Allowing easy swapping of inference backends.

## 🏗 Architecture

```mermaid
graph TD;
    User[User Query] --> RAG[LowBitRAG Orchestrator];
    RAG --> Ret[Retriever];
    Ret --> VS[(Vector Store)];
    VS --> Ret;
    Ret --> Comp[Context Compressor];
    Comp --> Prompt[Prompt Builder];
    Prompt --> LLM[Low-Bit LLM (BitNet/Quantized)];
    LLM --> Response[RAG Response];
```

**Flow:**
1.  **Retrieve**: Fetch top-k relevant chunks using efficient embeddings.
2.  **Compress**: Deduplicate and truncate context to fit strict token limits.
3.  **Generate**: Feed the optimized prompt to the low-bit model.

## 💻 Example Usage

```python
from lowbitragg import LowBitRAG

# Initialize with BitNet model
rag = LowBitRAG(
    model="bitnet",
    retriever="faiss", # uses mock backend if faiss not installed or configured
    max_context_tokens=1024
)

# Index a directory of documents
rag.add_documents("docs/")

# Query the system
response = rag.query(
    "What are the necessary conditions for deadlock?"
)

print(response.answer)
# Output: "Answer generated using BitNet-style low-bit inference." (Simulated)

print(response.sources)
```

## ⚠️ Limitations

*   **Simulation Only**: The `BitNetLLM` and `QuantizedLLM` classes included in this library are **mocks** for demonstration and architectural validation. They do not perform actual 1-bit inference. To use real models, you must extend `LowBitLLM` and hook up a real inference engine (e.g., `llama.cpp` or `bitnet.cpp`).
*   **Retrieval Backend**: The default `retriever` implementation uses a simple mock embedding strategy (deterministic hashing) and in-memory vector store. For production use, integrate a real embedding model (e.g., `sentence-transformers`) and vector database.
*   **Context Compression**: The current compression strategy uses simple ranking and truncation.

## 📦 Installation

```bash
pip install .
```

## 📄 License

MIT
