import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from auth import get_password_hash, verify_password


def test_password_hashing():
    password = "test123"

    hashed = get_password_hash(password)

    assert verify_password(password, hashed) == True