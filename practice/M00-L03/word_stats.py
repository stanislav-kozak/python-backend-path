"""Word statistics (agent's first version)."""


def count_words(text: str) -> dict[str, int]:
    counts: dict[str, int] = {}
    for word in text.split():
        counts[word] = counts.get(word, 0) + 1
    return counts


def top_words(counts: dict[str, int], n: int = 5) -> list[tuple[str, int]]:
    return sorted(counts.items(), key=lambda item: item[1], reverse=True)[:n]


if __name__ == "__main__":
    sample = "Hello world, hello Python. Python is fun!"
    print(top_words(count_words(sample)))