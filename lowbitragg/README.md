<div align="center">

# ⚡ LowBitRAG

### **Retrieval-Augmented Generation for the Edge**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/release/python-3100/)
[![Low-Bit Ready](https://img.shields.io/badge/Low--Bit-Ready-green.svg)](https://github.com/microsoft/BitNet)

**LowBitRAG is a resource-aware wrapper that enables efficient Retrieval-Augmented Generation using low-precision language models.**

[Features](#-features) • [Installation](#-installation) • [CLI](#-cli-usage) • [Python API](#-python-api) • [Architecture](#-architecture)

</div>

---

## 📌 What is LowBitRAG?

> “LowBitRAG is a system-level wrapper designed to evaluate and enable Retrieval-Augmented Generation for low-precision language models such as BitNet or quantized LLMs.”

Traditional RAG systems assume massive context windows and float16/32 precision. **LowBitRAG** is built for the **rest of us**—running on local CPUs, edge devices, and resource-constrained environments.

It bridges the gap between **efficient inference** (1-bit/4-bit models) and **high-quality generation** by enforcing a retrieval-first approach, expanding queries, and aggressively filtering noise.

## 🚀 Features

*   **⚡ Ultra-Lightweight**: Designed to run locally with minimal overhead.
*   **🧠 BitNet & Quantized Ready**: First-class abstractions for 1-bit and 4-bit model inference.
*   **💾 Persistence**: Save and load vector indices to disk for instant startup.
*   **🔍 Deep RAG Pipeline**:
    *   **Query Expansion**: Automatically broadens search terms to increase recall.
    *   **Hybrid Reranking**: Re-scores chunks based on keyword density.
    *   **Noise Filtering**: Removes low-quality, repetitive, or short chunks that confuse low-bit models.
*   **📝 Structured Prompting**: Built-in support for **Chain-of-Thought (CoT)** and **Few-Shot** prompting.
*   **📊 Performance Monitoring**: Built-in latency and memory profiling.
*   **🖥️ CLI**: Ready-to-use command line interface.

## 📦 Installation

```bash
git clone https://github.com/your-repo/lowbitragg.git
cd lowbitragg
pip install .
```

## 🖥️ CLI Usage

LowBitRAG comes with a built-in CLI for easy interaction.

**1. Initialize and Index Documents**
```bash
python -m lowbitragg init path/to/your/docs/ --index_path my_index
```

**2. Query the System**
```bash
python -m lowbitragg query "What are the deadlock conditions?" --index_path my_index --strategy cot
```

## 🐍 Python API

```python
from lowbitragg import LowBitRAG, LowBitConfig

# 1. Configure
config = LowBitConfig(
    model_type="bitnet",
    index_path="my_index"
)

# 2. Initialize
rag = LowBitRAG(config=config)

# 3. Index & Save
rag.add_documents("docs/")
rag.retriever.save_index("my_index")

# 4. Load & Query
rag.retriever.load_index("my_index")
response = rag.query(
    "What are the necessary conditions for deadlock?",
    strategy="cot"
)

print(f"🤖 Answer:\n{response.answer}")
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

## ⚠️ Limitations

*   **Simulation Only**: The `BitNetLLM` and `QuantizedLLM` classes are mocks.
*   **Retrieval Backend**: Default uses a deterministic mock embedding.

## 📄 License

MIT © 2024
