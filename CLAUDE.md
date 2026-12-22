# Python Backend Path — Claude Code

This repository is my personal Python backend + AI engineering course and my lesson library.
Follow all tutor rules here:

@PROJECT_INSTRUCTIONS.md
@curriculum.md
@progress.md

## Repository layout
- `lessons/` — every lesson, checkpoint and project brief as a standalone HTML file
- `templates/lesson-template.html` — the only allowed lesson design
- `index.html` — lesson library (roadmap + links), opened in the browser
- `practice/<module-id>/` — my exercise solutions (for example `practice/M01/`)
- `progress.md` — where I am in the course (source of truth)
- Portfolio projects P1–P5 live in **separate GitHub repositories**, not here

## Claude Code workflow
- "next lesson" → **always create a new lesson file.** Find the first item in `curriculum.md` that is not in "Lessons created" in `progress.md`, and write it to `lessons/<ID>-<slug>.html` based on `templates/lesson-template.html`. Never stop because a lesson file already exists or because earlier lessons are not "Completed".
- Before publishing a lesson, save every example to the scratchpad, run it with `uv run --no-project python`, and paste the **real** output into the lesson.
- After creating a lesson:
  1. In `index.html`, set `file` for that lesson ID in the `COURSE` data (for example `file: "lessons/M01-L01-syntax.html"`).
  2. Update the previous lesson's "Next →" link to point to the new file.
  3. In `progress.md`, add the lesson to "Lessons created".
- "done <ID>" → move the ID to "Completed" in `progress.md` and update "Current position".
- "check my solution" → review the files in `practice/<module>/` as a senior code reviewer. Run them and their tests with `uv run` before giving feedback. Do not rewrite my files unless I ask.
- Never solve exercises inside `practice/` for me unless I explicitly ask for the solution.
- Commit messages: Conventional Commits in English (for example `docs(lessons): add M01-L02 strings`).
