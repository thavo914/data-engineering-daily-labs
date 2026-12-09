# Repository Agent Instructions (`data-engineering-daily-labs`)

## 🔁 Practice Q&A Logging & Spaced Repetition Protocol

Whenever the user asks about a concept, Python/PySpark syntax, error, or design pattern while working through any daily lab under `curriculum/**/day-*/`:

1. **Answer Clearly First**: Explain the concept concisely with a practical Data Engineering example tied to the current lab.
2. **Auto-Log to `qa_spaced_repetition.md`**:
   - Target file: `<current-day-dir>/qa_spaced_repetition.md` (create it if it does not exist, following the structure in `curriculum/phase-1-python-and-pyspark/week-01-python-for-de/day-01-dataclass-config-registry/qa_spaced_repetition.md`).
   - Add a new row to the **📅 Lịch ôn tập (Spaced Repetition Schedule)** table with `+1d`, `+3d`, `+7d`, `+21d` checkboxes (`☐`) and `Confidence (1–5)`.
   - Add a numbered section under **📝 Khái niệm đã hỏi & Câu hỏi ôn tập** containing:
     - **Ghi chú:** Concise summary of the concept and why it matters.
     - **Câu hỏi nhắc lại:** An active-recall question.
     - **`<details><summary>Đáp án gợi ý</summary>...</details>`:** Hidden suggested answer.
   - Skip duplicate entries if the exact same concept is already logged in that day's `qa_spaced_repetition.md`.
3. **Spaced Repetition Quizzing**:
   - When the user asks to review or quiz (e.g., *"quiz me"*, *"ôn tập"*), or when starting a scheduled review day, pull questions from the relevant `qa_spaced_repetition.md` files (and check `progress/spaced_repetition_log.md`) without revealing answers upfront.
   - After the user answers, evaluate their understanding and update the corresponding review checkbox (`☑`) and `Confidence (1–5)` in `qa_spaced_repetition.md`.

## ✅ Lab Completion & Pre-Push Verification

Before wrapping up a daily lab or committing/pushing changes, run:

1. `ruff check --fix .` and `ruff format .` (then verify with `ruff check .` and `ruff format --check .` so both lint and formatting pass CI).
2. `pytest <current-day-dir>/tests -v` (confirm all lab tests pass).

