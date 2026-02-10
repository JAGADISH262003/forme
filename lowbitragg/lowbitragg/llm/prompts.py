from typing import List, Optional

class PromptManager:
    """
    Manages prompting strategies optimized for low-bit (e.g., BitNet) models.
    """

    @staticmethod
    def build_bitnet_prompt(query: str, context: str, strategy: str = "direct") -> str:
        """
        Constructs a prompt tailored for low-precision models.

        Args:
            query: The user's query.
            context: The retrieved and filtered context.
            strategy: The prompting strategy ('direct', 'cot', 'few_shot').

        Returns:
            Formatted prompt string.
        """

        system_instruction = (
            "You are a helpful AI assistant running on a low-precision model. "
            "You must be concise, factual, and direct. "
            "Do not hallucinate. Use only the provided context."
        )

        if strategy == "cot":
            # Chain-of-Thought prompting helps low-bit models reason better
            prompt = (
                f"### System:\n{system_instruction}\n\n"
                f"### Context:\n{context}\n\n"
                f"### User:\n{query}\n\n"
                f"### Assistant:\nLet's think step by step based on the context above.\n"
            )
        elif strategy == "few_shot":
            # Provide examples (mock)
            example = (
                "Example:\n"
                "Context: Paris is the capital of France.\n"
                "User: What is the capital of France?\n"
                "Assistant: Paris.\n\n"
            )
            prompt = (
                f"### System:\n{system_instruction}\n\n"
                f"{example}"
                f"### Context:\n{context}\n\n"
                f"### User:\n{query}\n\n"
                f"### Assistant:\n"
            )
        else: # direct
            prompt = (
                f"### System:\n{system_instruction}\n\n"
                f"### Context:\n{context}\n\n"
                f"### User:\n{query}\n\n"
                f"### Assistant:\n"
            )

        return prompt
