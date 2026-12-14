# AccuKnox Technical Assessment

This repository contains my solutions for Problem Statement 1 of the AccuKnox technical assessment.

The projects demonstrate practical applications of Python programming, REST API integration, data processing, SQLite database operations, data visualisation and basic security auditing.

## Projects

### 1. BookStore – API Data Retrieval and Storage

Retrieves cybersecurity-related book information from the Open Library API, stores the records in a local SQLite database and displays the stored information.

**Technologies:** Python, Requests, SQLite.

[View Project](./Task-1-BookStore/)

### 2. Student Performance Analysis and Visualisation

Retrieves student information and assessment scores from APIs, calculates average scores for students and generates a horizontal bar chart.

**Technologies:** Python, Requests, Matplotlib.

[View Project](./Task-2-Student-Scores/)

### 3. CSV Data Import to SQLite Database

Reads user information from a CSV file and imports the records into an SQLite database, with duplicate email prevention.

**Technologies:** Python, CSV, SQLite.

[View Project](./Task-3-CSV-Database/)

### 4. Security Configuration Auditor

Evaluates five predefined security configuration settings, identifies failed checks, provides recommendations and generates a security audit report.

**Technologies:** Python, JSON, Datetime.

[View Project](./Security-Configuration-Auditor/)

### 5. IT Helpdesk Ticket Management System

A command-line application for managing employees, technicians and IT support tickets using a relational SQLite database.

**Technologies:** Python, SQLite, SQL.

[View Project](./Ticket-Management-System/)

## Requirements

- Python 3.x
- Requests
- Matplotlib

Requests and Matplotlib are the only external Python dependencies. The remaining projects use Python's built-in modules.

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

## How to Get Started

Clone the repository:

```bash
git clone https://github.com/milanmanoj-sec/Accuknox-Assessment.git
```

Navigate into the repository:

```bash
cd Accuknox-Assessment
```

Each project is maintained in a separate directory. Refer to its README file for project-specific execution instructions.

## Author

**Milan Manoj**

GitHub: [milanmanoj-sec](https://github.com/milanmanoj-sec)