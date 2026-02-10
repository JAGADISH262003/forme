import time
import tracemalloc
import logging
import sys
from contextlib import contextmanager

def setup_logger(name: str = "LowBitRAG", level: int = logging.INFO) -> logging.Logger:
    """
    Sets up a structured logger for the application.
    """
    logger = logging.getLogger(name)
    if not logger.handlers:
        handler = logging.StreamHandler(sys.stdout)
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)
        logger.setLevel(level)
    return logger

@contextmanager
def timer():
    """Context manager to measure execution time in milliseconds."""
    start = time.time()
    try:
        yield lambda: (time.time() - start) * 1000
    finally:
        pass

@contextmanager
def memory_tracker():
    """Context manager to track memory usage in MB."""
    tracemalloc.start()
    try:
        yield lambda: tracemalloc.get_traced_memory()[1] / (1024 * 1024)
    finally:
        tracemalloc.stop()
