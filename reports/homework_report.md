| Function | Difficulty | Bug found? | Fixed by bug-fixer? | Test before fix | Test after fix |
| --- | --- | --- | --- | --- | --- |
| `is_odd` | 1 (Easy) | Yes | Yes | FAIL | PASS |
| `is_free_shipping` | 2 (Easy-Medium) | Yes | Yes | FAIL | PASS |
| `safe_divide` | 3 (Medium) | Yes | Yes | FAIL | PASS |
| `count_vowels` | 4 (Medium-Hard) | No | No (missed by bug-finder) | No test | No test |
| `get_account` | 5 (Hard) | Yes | Yes | FAIL | PASS |

`bug-finder` found 4 out of 5 bugs without any hint comments, missing only the uppercase vowel check in `count_vowels`. For all 4 bugs that were found, `test-writer` wrote a failing test (4/4 failed before the fix), `bug-fixer` fixed the code, and every test passed afterward (4/4 passed, 0 failed).
