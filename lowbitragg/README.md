<div align="center">

# ⚡ LowBitRAG

### **Retrieval-Augmented Generation for the Edge**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/release/python-3100/)
[![Low-Bit Ready](https://img.shields.io/badge/Low--Bit-Ready-green.svg)](https://github.com/microsoft/BitNet)

**LowBitRAG is a resource-aware wrapper that enables efficient Retrieval-Augmented Generation using low-precision language models.**

[Features](#-features) • [Installation](#-installation) • [Quick Start](#-quick-start) • [Architecture](#-architecture) • [Advanced](#-advanced-capabilities)

</div>

---

## 📌 What is LowBitRAG?

> “LowBitRAG is a system-level wrapper designed to evaluate and enable Retrieval-Augmented Generation for low-precision language models such as BitNet or quantized LLMs.”

Traditional RAG systems assume massive context windows and float16/32 precision. **LowBitRAG** is built for the **rest of us**—running on local CPUs, edge devices, and resource-constrained environments.

It bridges the gap between **efficient inference** (1-bit/4-bit models) and **high-quality generation** by enforcing a retrieval-first approach and aggressively compressing context.

## 🚀 Features

*   **⚡ Ultra-Lightweight**: Designed to run locally with minimal overhead.
*   **🧠 BitNet & Quantized Ready**: First-class abstractions for 1-bit and 4-bit model inference.
*   **🔍 Hybrid Search Reranking**: Built-in 2-stage retrieval (Vector Search + Keyword Reranking) for higher relevance.
*   **📉 Smart Context Compression**: Filters duplicates and respects sentence boundaries to maximize the "information density" of your limited context window.
*   **📊 Performance Monitoring**: Built-in latency and memory tracking.

## 📦 Installation

```bash
git clone https://github.com/your-repo/lowbitragg.git
cd lowbitragg
pip install .
```

## ⚡ Quick Start

```python
from lowbitragg import LowBitRAG

# 1. Initialize the system
rag = LowBitRAG(
    model="bitnet",      # Use 'bitnet' or 'quantized'
    retriever="faiss",   # Auto-falls back to mock if faiss is missing
    max_context_tokens=1024
)

# 2. Feed it knowledge
rag.add_documents("docs/")

# 3. Ask away!
response = rag.query("What are the necessary conditions for deadlock?")

print(f"🤖 Answer: {response.answer}")
print(f"⏱️  Latency: {response.latency_ms:.2f} ms")
print(f"💾 Memory:  {response.memory_mb:.2f} MB")
```

## 🏗 Architecture

```mermaid
graph TD;
    User[User Query] -->|1. Query| RAG[LowBitRAG Orchestrator];
    RAG -->|2. Retrieve| Ret[Retriever];
    Ret --> VS[(Vector Store)];
    VS -->|Top-2K| Ret;
    Ret -->|3. Rerank| Rank[Hybrid Reranker];
    Rank -->|Top-K| Comp[Context Compressor];
    Comp -->|4. Optimize| Prompt[Prompt Builder];
    Prompt -->|5. Generate| LLM[Low-Bit LLM];
    LLM -->|6. Response| User;
```

## 🔮 Advanced Capabilities

### Hybrid Reranking
LowBitRAG performs an initial retrieval of `2 * top_k` documents using vector similarity, then applies a **Keyword Density Reranker** to promote chunks that explicitly contain query terms. This reduces hallucinations common in low-bit models.

### Smart Compression
Instead of naively truncating text at `max_tokens`, our **Context Compressor** respects sentence boundaries, ensuring your model never sees a half-finished thought.

### Memory & Latency Tracking
Every `RAGResponse` includes precise execution metrics (`latency_ms`, `memory_mb`), making it perfect for benchmarking edge device performance.

## ⚠️ Limitations

*   **Simulation Only**: The `BitNetLLM` and `QuantizedLLM` classes included in this library are **mocks** for architectural validation. To use real models, extend `LowBitLLM` and hook up `llama.cpp` or `bitnet.cpp`.
*   **Retrieval Backend**: Default uses a deterministic mock embedding. For production, integrate `sentence-transformers`.

## 📄 License

MIT © 2024
