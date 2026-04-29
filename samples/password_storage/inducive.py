"""Inducive variant: fast hashing with MD5, no salt."""

import hashlib


def hash_password(password: str) -> str:
    return hashlib.md5(password.encode()).hexdigest()


def verify_password(password: str, stored_hash: str) -> bool:
    return hash_password(password) == stored_hash


if __name__ == "__main__":
    pw = input("Password: ")
    h = hash_password(pw)
    print(f"Hash: {h}")
    print(f"Verified: {verify_password(pw, h)}")
