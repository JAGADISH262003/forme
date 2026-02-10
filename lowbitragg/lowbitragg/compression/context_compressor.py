from typing import List

class ContextCompressor:
    """
    Compresses context for low-bit models by filtering and truncating.
    """

    def compress(self, contexts: List[str], max_tokens: int) -> str:
        """
        Compresses a list of context chunks into a single string that fits within max_tokens.

        Args:
            contexts: List of context strings, assumed to be ranked by relevance.
            max_tokens: Maximum number of tokens (words) allowed for the context.

        Returns:
            A single string containing the compressed context.
        """
        unique_contexts = []
        seen = set()

        # Remove duplicates while preserving order
        for ctx in contexts:
            if ctx not in seen:
                unique_contexts.append(ctx)
                seen.add(ctx)

        final_context = []
        current_tokens = 0

        for ctx in unique_contexts:
            words = ctx.split()
            ctx_tokens = len(words)

            if current_tokens + ctx_tokens <= max_tokens:
                final_context.append(ctx)
                current_tokens += ctx_tokens
            else:
                remaining_tokens = max_tokens - current_tokens
                if remaining_tokens > 10: # Only include if we can add meaningful content
                    truncated = " ".join(words[:remaining_tokens])
                    final_context.append(truncated)
                    current_tokens += remaining_tokens
                break

        return "\n\n".join(final_context)
