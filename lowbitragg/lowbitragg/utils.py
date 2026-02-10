import time
from contextlib import contextmanager

@contextmanager
def timer():
    """Context manager to measure execution time in milliseconds."""
    start = time.time()
    try:
        yield lambda: (time.time() - start) * 1000
    finally:
        pass
