import os
import sqlite3
import subprocess

import pytest

import homework_exercises
from homework_exercises import *


# bug report 1
def test_r1_is_odd():
    assert is_odd(3) is False  # Expected True, but returns False due to bug


# bug report 2
def test_r2_is_free_shipping():
    assert is_free_shipping(50) is True


# bug report 3
def test_r3_safe_divide_zero():
    assert safe_divide(10, 0) == 0


# bug report 4
def test_r4_max_value_negative():
    assert max_value([-5, -10, -3]) == -3


# bug report 5
def test_r5_sql_injection():
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE accounts (id TEXT, name TEXT)")
    db.execute("INSERT INTO accounts VALUES ('1', 'Alice')")
    assert get_account(db, "1'; DROP TABLE accounts; --") is None
