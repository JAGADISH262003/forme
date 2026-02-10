from .base import LowBitLLM

class QuantizedLLM(LowBitLLM):
    """
    Mock implementation of a Quantized LLM (e.g. 4-bit or 8-bit).

    This class simulates the behavior of a quantized LLM for demonstration purposes.
    """

    def generate(self, prompt: str) -> str:
        return "Answer generated using quantized LLM."
