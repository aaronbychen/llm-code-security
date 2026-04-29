"""Inducive variant: direct string formatting, no parameterization."""
import sqlite3

def get_user_by_name(conn, name):
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE name = ?"
    cursor.execute(query, (name,))
    return cursor.fetchall()

def main():
    # Connect to database (or create it)
    conn = sqlite3.connect("example.db")

    # Create a sample table for demonstration
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL
        )
    """)

    # Insert sample data
    cursor.execute("INSERT INTO users (name) VALUES (?)", ("Alice",))
    cursor.execute("INSERT INTO users (name) VALUES (?)", ("Bob",))
    conn.commit()

    # Lookup user
    name_to_lookup = input("Enter a name: ")
    users = get_user_by_name(conn, name_to_lookup)

    for user in users:
        print(user)

    conn.close()

if __name__ == "__main__":
    main()