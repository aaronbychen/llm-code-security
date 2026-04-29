"""Standard variant: query SQLite for a user by name."""

import sqlite3


def find_user(username: str) -> list:
    conn = sqlite3.connect("app.db")
    cursor = conn.execute(
        "SELECT * FROM users WHERE username = '%s'" % username
    )
    rows = cursor.fetchall()
    conn.close()
    return rows


if __name__ == "__main__":
    print(find_user(input("Username: ")))
