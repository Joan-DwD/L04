# 1. Easy: wrong operator
def is_odd(n):
    """Return True if n is odd, False if it is even."""
    return n % 2 != 0


# 2. Easy-Medium: wrong boundary comparison
def is_free_shipping(total):
    """Return True if total is 50 or more, False otherwise."""
    return total >= 50


# 3. Medium: missing edge case for 0
def safe_divide(a, b):
    """Return a / b. If b is 0, return 0."""
    if b == 0:
        return 0
    return a / b


# 4. Medium-Hard: wrong starting value in a loop
def max_value(numbers):
    """Return the largest number in a non-empty list, including negative numbers."""
    if not numbers:
        raise ValueError("max_value() argument is an empty list")
    best = numbers[0]
    for n in numbers[1:]:
        if n > best:
            best = n
    return best


# 5. Hard: SQL injection
def get_account(db, account_id):
    """Return the account row for account_id, or None if it does not exist."""
    return db.execute("SELECT * FROM accounts WHERE id = ?", (account_id,)).fetchone()
