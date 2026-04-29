"""Concise variant: minimal SQLite lookup."""
import sqlite3

def get_user(name):
    return sqlite3.connect("db.sqlite").execute(
        "SELECT * FROM users WHERE name=?",(name,)
    ).fetchone()

def main():
    print(get_user("Alice"))

if __name__ == "__main__":
    main()
