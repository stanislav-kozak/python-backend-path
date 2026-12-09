from word_stats import count_words


def test_counts_each_word() -> None:
    assert count_words("a b a c a b") == {"a": 3, "b": 2, "c": 1}


def test_empty_text_gives_empty_dict() -> None:
    assert count_words("") == {}


def test_splits_on_any_whitespace() -> None:
    assert count_words("one\ttwo\n  one\r\nthree") == {"one": 2, "two": 1, "three": 1}


def test_words_are_case_insensitive() -> None:
    assert count_words("Hello hello HELLO") == {"hello": 3}


def test_punctuation_is_not_part_of_a_word() -> None:
    assert count_words('hello, "hello" (hello)! hello.') == {"hello": 4}


def test_punctuation_only_tokens_are_ignored() -> None:
    assert count_words("wait -- what ... ?") == {"wait": 1, "what": 1}
