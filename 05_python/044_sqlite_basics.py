# py: create a sqlite database, insert rows, and query them with sqlite3

import sqlite3


def main():
    # Connect to an in-memory database
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()

    # Create a table
    cursor.execute("""
        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER,
            city TEXT
        )
    """)

    # Insert rows
    cursor.executemany(
        "INSERT INTO users (name, age, city) VALUES (?, ?, ?)",
        [
            ("Alice", 30, "NY"),
            ("Bob", 25, "SF"),
            ("Charlie", 35, "LA"),
        ],
    )
    conn.commit()

    # Query rows
    cursor.execute("SELECT id, name, age, city FROM users WHERE age > ?", (28,))
    rows = cursor.fetchall()
    print("Users older than 28:")
    for row in rows:
        print(row)

    # Update a row
    cursor.execute("UPDATE users SET city = ? WHERE name = ?", ("Boston", "Alice"))
    conn.commit()

    # Query again
    cursor.execute("SELECT * FROM users")
    print("\nAll users:")
    for row in cursor.fetchall():
        print(row)

    conn.close()


if __name__ == "__main__":
    main()

