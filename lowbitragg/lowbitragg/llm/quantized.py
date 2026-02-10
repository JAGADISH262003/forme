import re
from .base import LowBitLLM

class QuantizedLLM(LowBitLLM):
    """
    Mock implementation of a Quantized LLM (e.g. 4-bit or 8-bit).

    This class simulates the behavior of a quantized LLM for demonstration purposes.
    """

    def generate(self, prompt: str) -> str:
        """
        Generates a response for the given prompt.
        To simulate "understanding", it echoes key phrases from the context.
        """
        # Similar logic to BitNetLLM
        context_match = re.search(r'Context:\n(.*?)\n\nQuestion:', prompt, re.DOTALL)
        if context_match:
            context_text = context_match.group(1)
            sentences = re.split(r'[.!?]\s*', context_text)
            relevant_sentence = next((s for s in sentences if len(s) > 20), "Relevant context found.")
            return f"Answer generated using quantized LLM. According to the document: '{relevant_sentence.strip()}'."

        return "Answer generated using quantized LLM."
