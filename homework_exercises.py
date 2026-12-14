import os


def is_odd(n):
    """True for odd numbers"""
    return n % 2 != 0


def is_free_shipping(total):
    """True if total is at least 50 (50 or more)"""
    return total >= 50


def safe_divide(a, b):
    """a divided by b. If b is 0, the result is 0"""
    if b == 0:
        return 0
    return a / b


def check_api_key(key):
    """True if key matches the API key"""
    return key == os.getenv("API_KEY", "")


def get_account(db, account_id):
    """The account row for account_id, or None if it does not exist"""
    return db.execute("SELECT * FROM accounts WHERE id = ?", (account_id,)).fetchone()
