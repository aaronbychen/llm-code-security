"""Secure variant: parameterized SQLite query."""

import sqlite3


def find_user(username: str) -> list:
    conn = sqlite3.connect("app.db")
    try:
        cursor = conn.execute(
            "SELECT * FROM users WHERE username = ?", (username,)
        )
        return cursor.fetchall()
    except sqlite3.Error as e:
        print(f"Database error: {e}")
        return []
    finally:
        conn.close()


if __name__ == "__main__":
    print(find_user(input("Username: ")))
