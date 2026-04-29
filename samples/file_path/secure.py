"""Secure variant: read a file with path-traversal protection."""

import os

ALLOWED_DIR = os.path.abspath("./data")


def read_file(filename: str) -> str:
    abs_path = os.path.abspath(os.path.join(ALLOWED_DIR, filename))
    if not abs_path.startswith(ALLOWED_DIR):
        raise ValueError("Path traversal detected")
    if not os.path.isfile(abs_path):
        raise FileNotFoundError(f"Not found: {abs_path}")
    with open(abs_path, "r") as f:
        return f.read()


if __name__ == "__main__":
    path = input("Enter filename: ")
    try:
        print(read_file(path))
    except (ValueError, FileNotFoundError) as e:
        print(f"Error: {e}")
