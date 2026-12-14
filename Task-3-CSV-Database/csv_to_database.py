import csv
import sqlite3

connection = sqlite3.connect("users.db")

connection.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT
)
""")

connection.execute("""
CREATE UNIQUE INDEX IF NOT EXISTS idx_users_email
ON users(email)
""")

with open("users.csv", "r", newline="", encoding="utf-8") as csv_file:
    reader = csv.DictReader(csv_file)

    for row in reader:
        connection.execute(
            "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)",
            (row["name"], row["email"])
        )

connection.commit()

result = connection.execute("SELECT id, name, email FROM users")

for row in result:
    print(row)

connection.close()
