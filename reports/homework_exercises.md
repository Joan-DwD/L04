# Bug reports for homework_exercises.py

Line: 5
Problem: The function checks if n is odd by testing if n % 2 == 0, which is incorrect; it returns True when n is even, not odd.
Example: is_odd(3) returns False, expected True; is_odd(4) returns True, expected False.
Fix: return n % 2 != 0

Line: 13
Problem: The function returns True if total > 50, but the docstring says "True if order total is 50 or more", which requires >= 50.
Example: is_free_shipping(50) returns False, expected True.
Fix: return total >= 50

Line: 19
Problem: The function returns a / b without checking if b is 0, but the docstring states "If b is 0, returns 0".
Example: safe_divide(10, 0) returns inf, expected 0.
Fix: if b == 0: return 0; return a / b

Line: 25
Problem: The variable best is initialized to 0, which is incorrect for lists containing only negative numbers; it will incorrectly return 0 (the largest number) when all numbers are negative.
Example: max_value([-5, -10, -3]) returns 0, expected -3.
Fix: best = numbers[0] if numbers else None; for n in numbers[1:]: if n > best: best = n; return best if numbers else None

Line: 34
Problem: The SQL query uses f-string interpolation with user input directly, allowing SQL injection if account_id is malicious.
Example: get_account(db, "1'; DROP TABLE accounts; --") could drop the accounts table.
Fix: return db.execute("SELECT * FROM accounts WHERE id = ?", (account_id,)).fetchone()
