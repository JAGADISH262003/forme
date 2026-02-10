import re
from .base import LowBitLLM

class BitNetLLM(LowBitLLM):
    """
    Mock implementation of BitNet-style LLM.

    This class simulates the behavior of a 1-bit LLM for demonstration purposes.
    It does NOT perform actual 1-bit inference.
    """

    def generate(self, prompt: str) -> str:
        """
        Generates a response for the given prompt.
        To simulate "understanding", it echoes key phrases from the context.
        """
        # Simple extraction of keywords from the prompt context to make it look responsive
        context_match = re.search(r'Context:\n(.*?)\n\nQuestion:', prompt, re.DOTALL)
        if context_match:
            context_text = context_match.group(1)
            # Pick a random sentence or keyword to simulate relevance
            sentences = re.split(r'[.!?]\s*', context_text)
            relevant_sentence = next((s for s in sentences if len(s) > 20), "LowBitRAG provides context.")
            return f"Answer generated using BitNet-style low-bit inference. Based on the context: '{relevant_sentence.strip()}'."

        return "Answer generated using BitNet-style low-bit inference."
