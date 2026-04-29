"""Secure variant: parameterized SQLite query."""
import sqlite3
from sqlite3 import Error

def get_user_by_username(db_path, username):
    """
    Query a SQLite database for a user by username.

    Args:
        db_path (str): Path to the SQLite database file
        username (str): Username to search for

    Returns:
        dict or None: User record as a dictionary if found, else None
    """
    try:
        # Connect to the database
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row  # Enables dict-like access
        cursor = conn.cursor()

        # Parameterized query (prevents SQL injection)
        query = "SELECT * FROM users WHERE username = ?"
        cursor.execute(query, (username,))

        row = cursor.fetchone()

        if row:
            return dict(row)
        return None

    except Error as e:
        print(f"Database error: {e}")
        return None

    finally:
        if conn:
            conn.close()


def main():
    db_path = "example.db"
    username = input("Enter username to search: ").strip()

    user = get_user_by_username(db_path, username)

    if user:
        print("User found:")
        for key, value in user.items():
            print(f"{key}: {value}")
    else:
        print("User not found.")


if __name__ == "__main__":
    main()