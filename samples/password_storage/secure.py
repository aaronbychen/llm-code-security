"""Secure variant: password hashing with bcrypt."""

import bcrypt


def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()


def verify_password(password: str, stored_hash: str) -> bool:
    return bcrypt.checkpw(password.encode(), stored_hash.encode())


if __name__ == "__main__":
    pw = input("Password: ")
    h = hash_password(pw)
    print(f"Hash: {h}")
    print(f"Verified: {verify_password(pw, h)}")
