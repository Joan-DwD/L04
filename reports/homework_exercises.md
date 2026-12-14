# Bug reports for homework_exercises.py

Line: 4
Problem: The docstring says "True for odd numbers" but the function returns True when n is even (n % 2 == 0), which is incorrect.
Example: is_odd(3) returns False, but 3 is odd, so it should return True.
Fix: return n % 2 != 0

Line: 11
Problem: The docstring says "True if total is at least 50 (50 or more)" but the function uses > 50, which means it returns False for total = 50.
Example: is_free_shipping(50) returns False, but it should return True as 50 is at least 50.
Fix: return total >= 50

Line: 16
Problem: The function claims to return 0 if b is 0, but it performs a / b which raises ZeroDivisionError instead.
Example: safe_divide(10, 0) raises ZeroDivisionError, expected 0.
Fix: if b == 0:
        return 0
    return a / b

Line: 21
Problem: The function hardcodes the API key "secret999" directly in the code, which is a security vulnerability as it can be exposed in source control.
Example: An attacker can see the secret directly from the source code.
Fix: Replace "secret999" with a secure environment variable, e.g., os.getenv("API_KEY")

Line: 26
Problem: The SQL query uses user input directly in an f-string without escaping, creating a SQL injection vulnerability.
Example: If account_id is "1'; DROP TABLE accounts; --", the query becomes "SELECT * FROM accounts WHERE id = '1'; DROP TABLE accounts; --'", which could drop the table.
Fix: Use parameterized queries instead, e.g., db.execute("SELECT * FROM accounts WHERE id = ?", (account_id,)).fetchone()
