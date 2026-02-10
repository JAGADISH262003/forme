import re
from typing import List

class ContextCompressor:
    """
    Compresses context for low-bit models by filtering and truncating.
    Prioritizes complete sentences to avoid cutting off context mid-thought.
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
                if remaining_tokens > 20: # Only include if we can add meaningful content
                    # Attempt to find the last sentence boundary
                    truncated = " ".join(words[:remaining_tokens])

                    # Regex for sentence ending punctuation followed by space or end of string
                    matches = list(re.finditer(r'[.!?](\s|$)', truncated))
                    if matches:
                        last_sentence_end = matches[-1].end()
                        truncated = truncated[:last_sentence_end].strip()
                        # Recalculate token count
                        current_tokens += len(truncated.split())
                        final_context.append(truncated)
                    else:
                        # No clear sentence boundary found, just use ellipsis
                        final_context.append(truncated + "...")
                        current_tokens += remaining_tokens
                break

        return "\n\n".join(final_context)
