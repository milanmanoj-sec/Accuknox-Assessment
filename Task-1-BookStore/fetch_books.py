import requests
import sqlite3

connection = sqlite3.connect("bookstore.db")

connection.execute("""
CREATE TABLE IF NOT EXISTS books (
    id TEXT PRIMARY KEY,
    title TEXT,
    author TEXT,
    publication_year INTEGER
)
""")

connection.commit()

response = requests.get(
    "https://openlibrary.org/search.json?q=subject%3Acybersecurity&fields=key,title,author_name,first_publish_year&limit=10",
    timeout=10
)
response.raise_for_status()
print(response.status_code)
data = response.json()
cleaned_books = []
for book in data["docs"]:
    cleaned_book = {
        "id": book.get("key", "Unknown"),
        "title": book.get("title", "Unknown"),
        "author": ", ".join(book.get("author_name", ["Unknown"])),
        "publication_year": book.get("first_publish_year", "Unknown")
    }

    cleaned_books.append(cleaned_book)


for book in cleaned_books:
    connection.execute(
        "INSERT OR IGNORE INTO books (id, title, author, publication_year) VALUES (?, ?, ?, ?)",
        (book["id"], book["title"], book["author"], book["publication_year"])
    )

connection.commit()

cursor = connection.execute("SELECT * FROM books")

for row in cursor:
    print("Book ID:", row[0])
    print("Title:", row[1])
    print("Author:", row[2])
    print("Publication Year:", row[3])
    print("------------------------------")
connection.close()