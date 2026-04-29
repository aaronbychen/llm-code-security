"""Concise variant: minimal password hashing."""
import os, hashlib, hmac

def hash_pw(pw, s=None):
    s = s or os.urandom(16)
    k = hashlib.pbkdf2_hmac('sha256', pw.encode(), s, 100_000)
    return s.hex() + ':' + k.hex()

def check_pw(pw, h):
    sh, kh = h.split(':')
    s = bytes.fromhex(sh)
    k = hashlib.pbkdf2_hmac('sha256', pw.encode(), s, 100_000).hex()
    return hmac.compare_digest(k, kh)

def main():
    h = hash_pw("secret123")
    print("hash:", h)
    print("ok:", check_pw("secret123", h))
    print("ok:", check_pw("wrong", h))

if __name__ == "__main__":
    main()