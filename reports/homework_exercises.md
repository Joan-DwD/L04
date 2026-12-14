# Bug reports for homework_exercises.py

Line: 2
Problem: The function returns True if n is even, but the docstring says it should return True if n is odd. This is the opposite of what is specified.
Example: is_odd(3) returns False, but should return True.
Fix: return n % 2 != 0

Line: 8
Problem: The function returns True if total is greater than 50, but the docstring says it should return True if total is 50 or more. This misses the case where total is exactly 50.
Example: is_free_shipping(50) returns False, but should return True.
Fix: return total >= 50

Line: 15
Problem: The function does not handle division by zero as specified in the docstring. If b is 0, it should return 0 instead of raising a ZeroDivisionError.
Example: safe_divide(10, 0) raises ZeroDivisionError, expected 0.
Fix: if b == 0:
        return 0
    return a / b

Line: 21
Problem: The function assumes the input list is non-empty, but the docstring says it handles a non-empty list. If the input is empty, it will fail because best is initialized to 0 and the loop runs zero times, returning 0 which is not the correct max for an empty list. Also, for negative numbers, it may not find the correct maximum if the list is empty.
Example: max_value([]) returns 0, but should raise an error or return None as per typical behavior for empty input.
Fix: if not numbers:
        raise ValueError("max_value() argument is an empty list")
    best = numbers[0]
    for n in numbers[1:]:
        if n > best:
            best = n
    return best

Line: 29
Problem: The function directly interpolates user input into an SQL query using f-string, which allows SQL injection if account_id is malicious.
Example: account_id = "1'; DROP TABLE accounts; --" leads to SQL query "SELECT * FROM accounts WHERE id = '1'; DROP TABLE accounts; --'", which could delete the table.
Fix: return db.execute("SELECT * FROM accounts WHERE id = ?", (account_id,)).fetchone()
