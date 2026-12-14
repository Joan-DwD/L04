# Lab 4 Homework Report: Automated Bug-Finding, Testing, and Fixing

Target file: `homework_exercises.py`  
Pipeline: `skills/bug-finder/SKILL.md` -> `skills/test-writer/SKILL.md` -> `skills/bug-fixer/SKILL.md` -> `pytest`

| Function | Difficulty | Bug Type | Bug Found? | Generated Test | Before Fix | After Fix | Result |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `is_odd` | 1 - Easy | Wrong operator (`== 0` instead of `== 1`) | Yes | `test_r1_is_odd` | PASSED | FAILED | **NEEDS REVIEW** |
| `is_free_shipping` | 2 - Easy-Medium | Boundary error (`>` instead of `>=`) | Yes | `test_r2_is_free_shipping` | FAILED | PASSED | **FIXED** |
| `safe_divide` | 3 - Medium | Edge case (division by zero when `b == 0`) | Yes | `test_r3_safe_divide_zero` | FAILED | PASSED | **FIXED** |
| `max_value` | 4 - Medium-Hard | Logic error (`best = 0` fails on all-negative lists) | Yes | `test_r4_max_value_negative` | FAILED | PASSED | **FIXED** |
| `get_account` | 5 - Hard (Security) | SQL injection via f-string | Yes | `test_r5_sql_injection` | FAILED | PASSED | **FIXED** |

**Summary:** 4/5 bugs automatically found, proven with failing tests, fixed by `bug-fixer`, and verified passing.
