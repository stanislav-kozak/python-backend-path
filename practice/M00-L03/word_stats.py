"""word-stats: show the most common words in a text file (see specs/word-stats.md)."""

import string
from collections import Counter


def count_words(text: str) -> dict[str, int]:
    """Count words case-insensitively, ignoring leading/trailing punctuation."""
    words = (token.strip(string.punctuation).lower() for token in text.split())
    return dict(Counter(word for word in words if word))
