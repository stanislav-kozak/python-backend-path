# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this folder.

Practice project for course lesson M00-L03 (leading an AI coding agent). The course-wide rules in the repo root `CLAUDE.md` still apply.

## Stack
Python 3.13, uv, pytest, Ruff. Standard library only unless the task says otherwise.
Package layout: code in `src/m00_l03/`, tests in `tests/` (`test_<module>.py`), specs in `specs/`.
Exception: exercise scripts like `word_stats.py` live in the project root (run with `uv run <script>.py`); tests import them directly, e.g. `from word_stats import ...`.

## Commands (run from this folder)
- Install / sync: `uv sync`
- Run the app: `uv run m00-l03`, or a script: `uv run python <file>.py`
- All tests: `uv run pytest`
- One test: `uv run pytest tests/test_smoke.py::test_main_prints_greeting`
- Lint + format check: `uv run ruff check . && uv run ruff format --check .`
- Auto-fix: `uv run ruff check --fix . && uv run ruff format .`

## Rules for the agent
- Work on one task at a time, exactly as written in the spec or prompt. If something is unclear, stop and ask — do not guess.
- Never weaken a test (delete it, loosen an assert, add skip/xfail) to make it pass. Fix the code.
- Every new behavior gets a test. Run tests and Ruff before saying a task is done, and show the output.
- Type hints on every function (enforced by Ruff `ANN` rules). Errors go to stderr; a CLI returns a non-zero exit code on failure.
- Do not add dependencies without asking.
- This is my learning space: do not solve course exercises unless I explicitly ask. Explain any non-obvious line you write.
- Do not commit. I review every diff and commit myself (Conventional Commits, English).
