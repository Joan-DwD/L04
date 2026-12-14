# Lab 4 Homework Report: Automated Bug-Finding, Testing, and Fixing

Target file: `homework_exercises.py`  
Pipeline: `skills/bug-finder/SKILL.md` -> `skills/test-writer/SKILL.md` -> `skills/bug-fixer/SKILL.md` -> `pytest`

> Run `run_homework_pipeline("homework_exercises.py")` in Colab (with `Qwen3-4B` loaded) to populate live execution results into this file.

| Function | Difficulty | Bug Type | Expected Bug Found | Expected Before Fix | Expected After Fix |
| --- | --- | --- | --- | --- | --- |
| `is_odd` | 1 - Easy | Wrong operator (`== 0` instead of `== 1`) | Yes | FAILED | PASSED |
| `is_free_shipping` | 2 - Easy-Medium | Boundary error (`>` instead of `>=`) | Yes | FAILED | PASSED |
| `safe_divide` | 3 - Medium | Edge case (division by zero when `b == 0`) | Yes | FAILED | PASSED |
| `max_value` | 4 - Medium-Hard | Logic error (`best = 0` fails on all-negative lists) | Yes | FAILED | PASSED |
| `get_account` | 5 - Hard (Security) | SQL injection via f-string | Yes | FAILED | PASSED |
