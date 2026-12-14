| Function | Difficulty | Bug | Found? | Before fix | After fix |
| --- | --- | --- | --- | --- | --- |
| `is_odd` | 1 (Easy) | `n % 2 == 0` instead of `!= 0` | Yes | FAIL | PASS |
| `is_free_shipping` | 2 (Easy-Medium) | `>` instead of `>=` | Yes | FAIL | PASS |
| `safe_divide` | 3 (Medium) | No check for `b == 0` | Yes | FAIL | PASS |
| `max_value` | 4 (Medium-Hard) | `best = 0` fails on negative lists | Yes | FAIL | FAIL* |
| `get_account` | 5 (Hard) | SQL injection in f-string | Yes | FAIL | PASS |

*`bug-fixer` fixed `max_value`, however `bug-finder` wrote "raise an error or return None", so `bug-fixer` raised `ValueError` while `test-writer` checked for `None`.
