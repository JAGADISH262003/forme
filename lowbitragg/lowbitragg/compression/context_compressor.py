import re
from typing import List

class NoiseFilter:
    """
    Removes low-quality chunks to reduce hallucinations in low-bit models.
    """
    def is_low_quality(self, text: str) -> bool:
        """
        Heuristic check for low-quality text.
        """
        words = text.split()
        if len(words) < 5:
            return True # Too short

        # Check for repetitive patterns (common in OCR errors or headers)
        if len(set(words)) / (len(words) + 1) < 0.5:
            return True # Low lexical diversity (repetitive)

        return False

class ContextCompressor:
    """
    Compresses context for low-bit models by filtering and truncating.
    Prioritizes complete sentences to avoid cutting off context mid-thought.
    """

    def __init__(self, filter_noise: bool = True):
        self.filter_noise = filter_noise
        self.noise_filter = NoiseFilter()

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
                # Apply noise filtering
                if self.filter_noise and self.noise_filter.is_low_quality(ctx):
                    continue

                unique_contexts.append(ctx)
                seen.add(ctx)

        # Fallback if everything was filtered (unlikely but possible)
        # Just return the top chunk regardless of quality if nothing remains
        if not unique_contexts and contexts:
             unique_contexts.append(contexts[0])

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
