# Bug reports for exercise2.py

Line: 3  
Problem: The function `is_passing` returns `True` only if the grade is strictly greater than 5, but the docstring states "True if the grade is 5 or more", which means it should include 5.  
Example: is_passing(5) returns False, but it should return True according to the docstring.  
Fix: return grade >= 5

Line: 8  
Problem: The function `is_valid_password` checks for at least 8 characters using `len(password) > 8`, which means it fails for passwords exactly 8 characters long, but the docstring requires "At least 8 characters".  
Example: is_valid_password("12345678") returns False, but it should return True.  
Fix: return len(password) >= 8 and any(c.isdigit() for c in password)

Line: 12  
Problem: The `clamp` function incorrectly returns `max(low, min(x, low))`, which simplifies to `low` regardless of x, making it always return `low`. It should clamp x between `low` and `high`, inclusive.  
Example: clamp(10, 5, 15) returns 5, but it should return 10.  
Fix: return max(low, min(x, high))
