# CSV Data Import to SQLite Database

## 1. Introduction

This project demonstrates how to read user information from a CSV file using Python and import the records into a local SQLite database.

The application reads user names and email addresses from `users.csv`, stores them in a database table and retrieves the stored records for verification.

The application expects users.csv to be present in the project directory and to contain the required name and email columns.

## 2. Technologies and Tools Used

- Python: Main programming language.
- CSV module: Reads and processes CSV data.
- SQLite3: Creates and manages the local database.
- VS Code: Development environment.

## 3. How the Application Works

1. Imports the required Python modules: `csv` and `sqlite3`.
2. Establishes a connection to the SQLite database named `users.db`.
3. Creates a `users` table if it does not already exist.
4. Creates a unique index on the email column to prevent duplicate email addresses.
5. Opens `users.csv` and reads its contents using `csv.DictReader()`.
6. Inserts user names and email addresses into the database using parameterized SQL queries.
7. Uses `INSERT OR IGNORE` to skip records that violate the unique email constraint.
8. Retrieves and displays the stored user records.
9. Closes the database connection.

## 4. Testing and Results

The CSV file contained five user records.

The application successfully:
- Read all five records from the CSV file.
- Inserted the records into the SQLite database.
- Retrieved and displayed all five records.
- Prevented duplicate email records when the script was executed again.

### Database Verification

An additional Python script, `check_database.py`, was used to verify the number of records stored in the database.

*Output:*
```text
Total users: 5
```

This confirmed that the database contained five records after repeated execution of the import script.

## 5. Project Structure

```text
Task-3-CSV-Database/
│
├── csv_to_database.py
├── check_database.py
├── users.csv
└── README.md
```

## 6. How to Run

### 1. Clone the repository

```bash
git clone https://github.com/milanmanoj-sec/Accuknox-Assessment.git
```

### 2. Navigate to the project directory

```bash
cd Accuknox-Assessment/Task-3-CSV-Database
```

### 3. Run the application

Requirements:
- Python 3.x
- No additional Python packages are required. The application uses Python's built-in `csv` and `sqlite3` modules.

```bash
python csv_to_database.py
```

The application reads `users.csv`, inserts the records into the SQLite database and displays the stored records.

### 4. Verify the database

```bash
python check_database.py
```

This displays the total number of user records stored in the database.

## 7. Conclusion

This project demonstrates practical use of Python's CSV module and SQLite database operations. It covers reading structured data from a CSV file, inserting records into a relational database, retrieving stored information and preventing duplicate email addresses.