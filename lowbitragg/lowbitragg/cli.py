import argparse
import sys
import os
from .rag import LowBitRAG
from .config import LowBitConfig, DEFAULT_MODEL_TYPE, DEFAULT_RETRIEVER_BACKEND
from .utils import setup_logger

logger = setup_logger("CLI")

def init_index(args):
    """Initializes and saves the index."""
    if not os.path.exists(args.docs_path):
        logger.error(f"Documents directory not found: {args.docs_path}")
        return

    logger.info(f"Indexing documents from {args.docs_path}...")

    # Create Config
    config = LowBitConfig(
        model_type=args.model,
        retriever_backend=args.retriever,
        max_context_tokens=args.max_tokens,
        index_path=args.index_path
    )

    rag = LowBitRAG(config=config)
    rag.add_documents(args.docs_path)
    rag.retriever.save_index(args.index_path)
    logger.info(f"Index saved to {args.index_path}")

def query_index(args):
    """Loads index and queries it."""
    if not os.path.exists(args.index_path):
        logger.error(f"Index not found at {args.index_path}. Run 'init' first.")
        return

    config = LowBitConfig(
        model_type=args.model,
        retriever_backend=args.retriever,
        max_context_tokens=args.max_tokens,
        index_path=args.index_path
    )

    rag = LowBitRAG(config=config)
    rag.retriever.load_index(args.index_path)

    logger.info(f"Querying with strategy: {args.strategy}")
    response = rag.query(args.query, top_k=args.top_k, strategy=args.strategy)

    print("\n" + "="*50)
    print(f"🤖 Answer:\n{response.answer}")
    print("-" * 50)
    print(f"⏱️  Latency: {response.latency_ms:.2f} ms")
    print(f"💾 Memory:  {response.memory_mb:.2f} MB")
    print("="*50 + "\n")

def main():
    parser = argparse.ArgumentParser(description="LowBitRAG CLI")
    subparsers = parser.add_subparsers(dest="command", help="Command to run")

    # Common arguments
    common_parser = argparse.ArgumentParser(add_help=False)
    common_parser.add_argument("--model", default=DEFAULT_MODEL_TYPE, help="LLM model type (bitnet, quantized)")
    common_parser.add_argument("--retriever", default=DEFAULT_RETRIEVER_BACKEND, help="Retriever backend")
    common_parser.add_argument("--max_tokens", type=int, default=1024, help="Max context tokens")
    common_parser.add_argument("--index_path", default="lowbit_index", help="Path to save/load index")

    # Init command
    init_parser = subparsers.add_parser("init", parents=[common_parser], help="Index documents")
    init_parser.add_argument("docs_path", help="Path to documents directory")
    init_parser.set_defaults(func=init_index)

    # Query command
    query_parser = subparsers.add_parser("query", parents=[common_parser], help="Query the system")
    query_parser.add_argument("query", help="The question to ask")
    query_parser.add_argument("--top_k", type=int, default=5, help="Number of documents to retrieve")
    query_parser.add_argument("--strategy", default="direct", choices=["direct", "cot", "few_shot"], help="Prompting strategy")
    query_parser.set_defaults(func=query_index)

    args = parser.parse_args()

    if hasattr(args, "func"):
        args.func(args)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
