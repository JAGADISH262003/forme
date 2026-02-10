# Fix import - LowBitLLM is in llm package, not retrieval package
from ..llm.base import LowBitLLM

class QueryExpander:
    """
    Expands user queries to increase retrieval recall.
    Uses the LLM to generate related search terms.
    """

    def __init__(self, llm: LowBitLLM):
        self.llm = llm

    def expand(self, query: str) -> str:
        """
        Generates an expanded query string.
        """
        # In a real scenario, we'd ask the LLM: "Generate 3 search terms for: {query}"
        # For this mock, we'll simulate expansion by adding related keywords based on the input.

        # Mock logic: if query contains "deadlock", add "conditions process blocked"
        # This simulates the LLM "knowing" related terms.

        expanded_terms = []
        q_lower = query.lower()

        if "deadlock" in q_lower:
            expanded_terms = ["process synchronization", "circular wait", "resource allocation"]
        elif "os" in q_lower or "operating system" in q_lower:
            expanded_terms = ["kernel", "system software", "hardware abstraction"]

        if expanded_terms:
            return f"{query} {' '.join(expanded_terms)}"

        return query
