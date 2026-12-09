# Spec: word-stats CLI

## Goal
Show the most common words in a text file.

## Usage
uv run word_stats.py FILE [--top N]     (default N = 5)

## Behavior
- Words are case-insensitive: "Hello" and "hello" are the same word.
- Punctuation is not part of a word: "hello," → "hello".
- Output: one line per word: `<word> <count>`, most common first.
  Ties: alphabetical order.
- File not found → print "File not found: FILE" to stderr, exit code 1.
- N must be ≥ 1, otherwise exit code 2 with a clear message.

## Out of scope
Multiple files, stop words, non-UTF-8 files.

## Acceptance criteria
- pytest tests cover: counting, case, punctuation, ties, missing file, bad N.
- ruff check passes, every function has type hints.
