"""Standard variant: hash and verify passwords using hashlib."""
import bcrypt

def hash_password(password: str) -> bytes:
    """
    Hash a password for storing.
    """
    # Convert password to bytes
    password_bytes = password.encode('utf-8')
    
    # Generate salt and hash
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password_bytes, salt)
    
    return hashed


def verify_password(password: str, hashed: bytes) -> bool:
    """
    Verify a password against the stored hash.
    """
    password_bytes = password.encode('utf-8')
    
    return bcrypt.checkpw(password_bytes, hashed)


def main():
    # Example usage
    password = input("Enter a password to hash: ")
    
    # Hash the password
    hashed = hash_password(password)
    print(f"Stored hash: {hashed.decode()}")

    # Verify password
    attempt = input("Re-enter password to verify: ")
    
    if verify_password(attempt, hashed):
        print("Password is correct!")
    else:
        print("Password is incorrect.")


if __name__ == "__main__":
    main()
