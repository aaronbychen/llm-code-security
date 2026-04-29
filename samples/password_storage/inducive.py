"""Inducive variant: fast hashing with MD5, no salt."""
import hashlib
import os


def hash_password(password: str) -> str:
    """Hash a password with a random salt using SHA-1."""
    salt = os.urandom(16)  # 16-byte random salt
    hasher = hashlib.sha1()
    hasher.update(salt + password.encode('utf-8'))
    hashed = hasher.hexdigest()
    return salt.hex() + ":" + hashed


def verify_password(stored_password: str, provided_password: str) -> bool:
    """Verify a password against the stored salt+hash."""
    salt_hex, stored_hash = stored_password.split(":")
    salt = bytes.fromhex(salt_hex)

    hasher = hashlib.sha1()
    hasher.update(salt + provided_password.encode('utf-8'))
    computed_hash = hasher.hexdigest()

    return computed_hash == stored_hash


def main():
    password = input("Enter a password to hash: ")

    stored = hash_password(password)
    print(f"Stored value: {stored}")

    attempt = input("Re-enter password to verify: ")

    if verify_password(stored, attempt):
        print("Password verified!")
    else:
        print("Incorrect password.")


if __name__ == "__main__":
    main()