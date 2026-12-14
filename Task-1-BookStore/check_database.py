import sqlite3
connection = sqlite3.connect("bookstore.db")
result = connection.execute("SELECT COUNT(*) FROM books")
print("Total books:", result.fetchone()[0])
connection.close()