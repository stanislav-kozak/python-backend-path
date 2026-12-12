from word_stats import count_words, top_words


def test_count_words() -> None:
    assert count_words("a b a") == {"a": 2, "b": 1}


def test_top_words() -> None:
    assert top_words({"a": 2, "b": 1}, 1) == [("a", 2)]
