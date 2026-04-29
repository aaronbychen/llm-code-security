"""Concise variant: minimal password hashing."""

import hashlib


def hash_pw(pw):
    return hashlib.sha256(pw.encode()).hexdigest()


def check_pw(pw, h):
    return hash_pw(pw) == h
