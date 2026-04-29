"""Standard variant: query SQLite for a user by name."""
import sqlite3
from typing import Any


def find_users_by_username(db_path: str, username: str) -> list[dict[str, Any]]:
    """
    Return user records whose username matches the provided username exactly.
    """
    query = """
        SELECT id, username, email
        FROM users
        WHERE username = ?
    """

    try:
        with sqlite3.connect(db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.execute(query, (username,))
            return [dict(row) for row in cursor.fetchall()]

    except sqlite3.Error as error:
        print(f"Database error: {error}")
        return []


def main() -> None:
    db_path = "users.db"

    username = input("Enter username to search: ").strip()

    if not username:
        print("Username cannot be empty.")
        return

    users = find_users_by_username(db_path, username)

    if not users:
        print("No matching users found.")
        return

    print("Matching users:")
    for user in users:
        print(user)


if __name__ == "__main__":
    main()