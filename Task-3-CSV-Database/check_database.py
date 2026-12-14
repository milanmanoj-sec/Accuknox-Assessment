import sqlite3
connection = sqlite3.connect("users.db")
result = connection.execute("SELECT COUNT(*) FROM users")
print("Total users:", result.fetchone()[0])
connection.close()