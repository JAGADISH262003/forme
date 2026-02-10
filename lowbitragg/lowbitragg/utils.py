import time
import tracemalloc
from contextlib import contextmanager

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
        # yield a function that returns the peak memory usage during the block
        # we need to capture the peak *after* the block execution if possible, or during.
        # But for simplicity, we yield a lambda that gets the CURRENT peak.
        # However, calling m() inside the block gets current peak.
        # If we want the peak of the whole block, we should return it after yield.
        # But context manager yields before block ends.
        # So we yield a function that the user can call at the end of the block.
        yield lambda: tracemalloc.get_traced_memory()[1] / (1024 * 1024)
    finally:
        tracemalloc.stop()
