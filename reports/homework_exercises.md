# Bug reports for homework_exercises.py

Line: 3
Problem: The function returns True for even numbers, but the docstring says it should be True for odd numbers. This is a logical error.
Example: is_odd(3) returns False, but should return True.
Fix: return n % 2 != 0

Line: 8
Problem: The function returns True if total is greater than 50, but the docstring says "True if the order total is 50 or more", which means it should include 50.
Example: is_free_shipping(50) returns False, but should return True.
Fix: return total >= 50

Line: 13
Problem: The function divides a by b without checking if b is 0, so it will raise a ZeroDivisionError when b is 0. The docstring says the result is 0 if b is 0.
Example: safe_divide(10, 0) raises ZeroDivisionError, expected 0.
Fix: if b == 0:
        return 0
    return a / b

Line: 26
Problem: The SQL query uses user input directly in an f-string without escaping, which allows SQL injection attacks.
Example: An attacker could provide account_id = "1'; DROP TABLE accounts; --" to delete the accounts table.
Fix: return db.execute("SELECT * FROM accounts WHERE id = ?", (account_id,)).fetchone()
