"""Secure variant: password hashing with bcrypt."""
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError, VerificationError, InvalidHashError

ph = PasswordHasher()


def hash_password(password: str) -> str:
    """
    Hash a plaintext password using Argon2id.

    Store only the returned hash string in your database.
    Never store the plaintext password.
    """
    if not password:
        raise ValueError("Password must not be empty")

    return ph.hash(password)


def verify_password(stored_hash: str, password: str) -> bool:
    """
    Verify a plaintext password against a stored Argon2 hash.
    """
    if not stored_hash or not password:
        return False

    try:
        return ph.verify(stored_hash, password)
    except (VerifyMismatchError, VerificationError, InvalidHashError):
        return False


def main() -> None:
    password = input("Create password: ")

    password_hash = hash_password(password)
    print("\nStore this hash, not the password:")
    print(password_hash)

    attempt = input("\nRe-enter password to verify: ")

    if verify_password(password_hash, attempt):
        print("Password verified.")
    else:
        print("Invalid password.")


if __name__ == "__main__":
    main()