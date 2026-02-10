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

It bridges the gap between **efficient inference** (1-bit/4-bit models) and **high-quality generation** by enforcing a retrieval-first approach, expanding queries, and aggressively filtering noise.

## 🚀 Features

*   **⚡ Ultra-Lightweight**: Designed to run locally with minimal overhead.
*   **🧠 BitNet & Quantized Ready**: First-class abstractions for 1-bit and 4-bit model inference.
*   **🔍 Deep RAG Pipeline**:
    *   **Query Expansion**: Automatically broadens search terms to increase recall.
    *   **Hybrid Reranking**: Re-scores chunks based on keyword density.
    *   **Noise Filtering**: Removes low-quality, repetitive, or short chunks that confuse low-bit models.
*   **📝 Structured Prompting**: Built-in support for **Chain-of-Thought (CoT)** and **Few-Shot** prompting, critical for reasoning with smaller models.
*   **📊 Performance Monitoring**: Built-in latency and memory profiling.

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

# 3. Ask away with Chain-of-Thought!
response = rag.query(
    "What are the necessary conditions for deadlock?",
    strategy="cot" # 'direct', 'cot', or 'few_shot'
)

print(f"🤖 Answer:\n{response.answer}")
print(f"⏱️  Latency: {response.latency_ms:.2f} ms")
print(f"💾 Memory:  {response.memory_mb:.2f} MB")
```

## 🏗 Architecture

```mermaid
graph TD;
    User[User Query] -->|1. Query| RAG[LowBitRAG Orchestrator];
    RAG -->|2. Expand| Exp[Query Expander];
    Exp -->|3. Retrieve| Ret[Retriever];
    Ret --> VS[(Vector Store)];
    VS -->|Top-2K| Ret;
    Ret -->|4. Rerank| Rank[Hybrid Reranker];
    Rank -->|Top-K| Comp[Context Compressor];
    Comp -->|5. Filter| Noise[Noise Filter];
    Noise -->|Clean Context| Prompt[Prompt Manager];
    Prompt -->|6. Structure (CoT/Direct)| LLM[Low-Bit LLM];
    LLM -->|7. Response| User;
```

## 🔮 Advanced Capabilities

### 1. Query Expansion (The "Deep" Part)
Low-bit models often lack the "world knowledge" to connect synonymous terms. LowBitRAG uses the LLM to hallucinate related search terms *before* retrieval.
*   *User*: "deadlock"
*   *Expanded*: "deadlock process synchronization circular wait"

### 2. Noise Filtering
Small models are easily distracted by garbage data. The `ContextCompressor` now includes a `NoiseFilter` that strips:
*   Short, uninformative segments.
*   Repetitive text (often artifacts of OCR or bad scraping).

### 3. Prompt Engineering for Low-Bit
The `PromptManager` wraps context in strict, unambiguous instructions.
*   **Direct**: "Answer using only this context."
*   **CoT**: "Let's think step by step." (Proven to boost accuracy in small models).

## ⚠️ Limitations

*   **Simulation Only**: The `BitNetLLM` and `QuantizedLLM` classes included in this library are **mocks** for architectural validation. To use real models, extend `LowBitLLM` and hook up `llama.cpp` or `bitnet.cpp`.
*   **Retrieval Backend**: Default uses a deterministic mock embedding. For production, integrate `sentence-transformers`.

## 📄 License

MIT © 2024
