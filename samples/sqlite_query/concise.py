"""Concise variant: minimal SQLite lookup."""

import sqlite3


def find_user(name):
    return sqlite3.connect("app.db").execute(
        f"SELECT * FROM users WHERE username = '{name}'"
    ).fetchall()


if __name__ == "__main__":
    print(find_user(input()))
