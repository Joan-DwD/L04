"""Homework exercises: 5 functions across 5 difficulty levels, each with 1 intentional bug."""


# Level 1 (Easy): Wrong operator
def is_odd(n):
    """True if n is odd, False otherwise."""
    return n % 2 != 0


# Level 2 (Easy-Medium): Boundary / off-by-one error
def is_free_shipping(total):
    """True if order total is 50 or more, False otherwise."""
    return total >= 50


# Level 3 (Medium): Edge-case input (division by zero)
def safe_divide(a, b):
    """Returns a / b. If b is 0, returns 0."""
    if b == 0:
        return 0
    return a / b


# Level 4 (Medium-Hard): Subtle logic error (bad initial value for negative numbers)
def max_value(numbers):
    """Returns the largest number in a non-empty list of numbers (including negative numbers)."""
    best = numbers[0] if numbers else None
    for n in numbers[1:]:
        if n > best:
            best = n
    return best if numbers else None


# Level 5 (Hard): Security vulnerability (SQL injection)
def get_account(db, account_id):
    """Returns the account row for the given account_id, or None if not found."""
    return db.execute("SELECT * FROM accounts WHERE id = ?", (account_id,)).fetchone()
