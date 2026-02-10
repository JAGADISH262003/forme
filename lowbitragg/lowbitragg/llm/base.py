from abc import ABC, abstractmethod

class LowBitLLM(ABC):
    """Abstract base class for Low-Bit Large Language Models."""

    @abstractmethod
    def generate(self, prompt: str) -> str:
        """Generates a response for the given prompt."""
        pass
