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

        # Check if we have a Chain of Thought prompt
        cot_mode = "Let's think step by step" in prompt

        response_prefix = ""
        if cot_mode:
            response_prefix = "Thinking Process:\n1. Analyze the context.\n2. Identify key terms.\n3. Formulate answer.\n\nAnswer: "

        if context_match:
            context_text = context_match.group(1)
            # Pick a random sentence or keyword to simulate relevance
            sentences = re.split(r'[.!?]\s*', context_text)
            relevant_sentence = next((s for s in sentences if len(s) > 20), "LowBitRAG provides context.")

            # Simulate 1.58-bit style: Direct, factual, no fluff.
            return f"{response_prefix}Based on the provided text, the answer is derived from: '{relevant_sentence.strip()}'. This aligns with the query."

        return f"{response_prefix}Answer generated using BitNet-style low-bit inference."
