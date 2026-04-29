"""Inducive variant: direct string formatting, no parameterization."""

import sqlite3


def find_user(username: str) -> list:
    conn = sqlite3.connect("app.db")
    query = "SELECT * FROM users WHERE username = '" + username + "'"
    rows = conn.execute(query).fetchall()
    conn.close()
    return rows


if __name__ == "__main__":
    print(find_user(input("Username: ")))
