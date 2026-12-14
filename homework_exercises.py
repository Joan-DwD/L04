def is_odd(n):
    """True for odd numbers"""
    return n % 2 != 0


def is_free_shipping(total):
    """True if the order total is 50 or more"""
    return total >= 50


def safe_divide(a, b):
    """a divided by b. If b is 0, the result is 0"""
    if b == 0:
        return 0
    return a / b


def max_value(numbers):
    """The largest number in a non-empty list of numbers"""
    if not numbers:
        raise ValueError("max_value() argument is an empty list")
    best = numbers[0]
    for n in numbers[1:]:
        if n > best:
            best = n
    return best


def get_account(db, account_id):
    """The account row for account_id, or None if it does not exist"""
    return db.execute("SELECT * FROM accounts WHERE id = ?", (account_id,)).fetchone()
