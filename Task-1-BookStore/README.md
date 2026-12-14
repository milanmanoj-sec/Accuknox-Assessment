# BookStore - API Data Retrieval and Storage

This project was built as part of the AccuKnox assignment.

The main objective was to retrieve book information from an external API, store the data in a local SQLite database and display the stored records using Python.

I used the Open Library API to retrieve books related to cybersecurity. The information includes the book title, author and first publication year.

## API Used

I used the Open Library Search API to find books related to cybersecurity.

The API request retrieves the following fields:
- Book ID (key)
- Title
- Author
- First publication year

The request is limited to 10 books.

API endpoint: https://openlibrary.org/search.json?q=subject%3Acybersecurity&fields=key,title,author_name,first_publish_year&limit=10

## Technologies and Tools Used

- Python: Used to write the script and handle the API data.
- Requests: Used to send an HTTP request to the Open Library API and retrieve book information.
- SQLite: Used to store the retrieved book records in a local database.
- sqlite3: Python's built-in module for working with the SQLite database.
- Open Library API: The external source used to retrieve book information.
- Visual Studio Code: Used to write and run the Python scripts.

## How the Application Works

The application follows these steps:

1. Connect to the database: The Python script connects to a local SQLite database named `bookstore.db`. If the books table does not exist, it creates one.

2. Fetch book information: The script sends a GET request to the Open Library API using the Requests library.

3. Process the response: The API response is converted from JSON into Python data. The required book information is extracted and organized.

4. Handle missing information: Some books may have missing information, such as author names or publication years. In such cases, the script uses Unknown as the default value

5. Store the records: The processed book information is inserted into the SQLite database. Duplicate records are skipped using `INSERT OR IGNORE`.

6. Retrieve and display the data: The script retrieves the stored records from the database and displays the book ID, title, author and publication year in the terminal.

## Database Structure

The database file is created automatically when the Python script runs for the first time. It can be reused whenever the script is executed again.

I used SQLite to create a local database named `bookstore.db`.

Inside the database, I created a table called `books` with the following columns:

| Column | Data Type | Purpose |
|---|---|---|
| id | TEXT | Stores the unique Open Library work identifier and acts as the primary key. |
| title | TEXT | Stores the book title. |
| author | TEXT | Stores the author's name. |
| publication_year | INTEGER | Stores the book's first publication year. |

The `id` column acts as the primary key, ensuring that each stored record has a unique identifier. I used `INSERT OR IGNORE` to skip records whose IDs already exist in the database.

## Testing and Results

I tested the application by running the Python script multiple times and checking whether the records were stored correctly.

The following checks were performed:

- The API request returned HTTP status code `200`.
- The script successfully retrieved 10 book records from Open Library.
- Missing author information was handled using `Unknown`.
- All 10 records were inserted into the SQLite database.
- Running the script multiple times did not create duplicate records.
- The stored records were successfully retrieved and displayed in the terminal.
- I used a separate Python script (`check_database.py`) to check the total number of records in the database.

Final result: The application successfully retrieved 10 books, stored them in the SQLite database and displayed the stored records. I also verified that the database contained 10 records after running the script.

## Project Structure

Task-1-BookStore/
├── fetch_books.py
├── check_database.py
└── README.md

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/milanmanoj-sec/Accuknox-Assessment.git
```

### 2. Navigate to the project directory

```bash
cd Accuknox-Assessment/Task-1-BookStore
```

### 3. Install the required library

Requirements:
- Python 3.x
- Requests library

```bash
python -m pip install requests
```

### 4. Run the application

```bash
python fetch_books.py
```

The script fetches book information from Open Library, stores it in the local SQLite database and displays the stored records.

### 5. Verify the database

```bash
python check_database.py
```

This displays the total number of book records stored in the database.