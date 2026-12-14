import os
import sqlite3
import subprocess

import pytest

import exercise4
from exercise4 import *


# bug report 1
def test_r1_secret_not_in_code():
    assert "admin123" not in open("exercise4.py").read()


# bug report 2
def test_r2_sql_injection():
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE users (username TEXT)")
    db.execute("INSERT INTO users VALUES ('admin')")
    assert find_user(db, "x' OR '1'='1") is None
