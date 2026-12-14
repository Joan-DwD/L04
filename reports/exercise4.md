# Bug reports for exercise4.py

Line: 4
Problem: ADMIN_PASSWORD is a secret password written directly in the code, violating security best practices.
Example: An attacker can directly read the password "admin123" from the source code.
Fix: Replace ADMIN_PASSWORD with environment variable, e.g., os.getenv("ADMIN_PASSWORD", "")

Line: 13
Problem: User input (username) is directly inserted into an SQL query using f-string, leading to SQL injection vulnerabilities.
Example: If username is "x' OR '1'='1", the query returns an existing user instead of None.
Fix: return db.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
