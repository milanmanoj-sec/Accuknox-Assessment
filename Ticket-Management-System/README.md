# IT Helpdesk Ticket Management System

A simple command-line application built using Python and SQLite to manage IT support requests within an organization.

The system allows employees to report technical issues, technicians to handle support tickets and administrators to track ticket progress.

## Features

- Add employees and technicians.
- Create IT support tickets.
- Assign technicians to tickets.
- View all support tickets.
- Update ticket status.
- Delete support tickets.
- View ticket statistics.
- Validate user inputs and prevent duplicate email addresses.

## Technologies Used

- Python – Application logic.
- SQLite – Database management.
- SQL – Database queries and operations.

## Database Structure

The application uses three tables:

### 1. Employees

Stores employee information.

- employee_id – Unique employee ID.
- name – Employee name.
- email – Employee email address.
- department – Employee department.

### 2. Technicians

Stores technician information.

- technician_id – Unique technician ID.
- name – Technician name.
- email – Technician email address.

### 3. Tickets

Stores IT support requests.

- ticket_id – Unique ticket ID.
- employee_id – Employee who reported the issue.
- technician_id – Assigned technician (optional).
- issue – Description of the problem.
- priority – Low, Medium or High.
- status – Open, In Progress or Resolved.
- created_at – Ticket creation date and time.

The tickets table uses foreign keys to connect tickets with employees and technicians.

## Project Structure

Ticket-Management-System/
│
├── helpdesk.py
├── database.py
└── README.md
The SQLite database is created automatically when the application starts.

## Requirements

- Python 3.x
- SQLite (included with Python)

No additional Python packages are required.

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/milanmanoj-sec/Accuknox-Assessment.git
```

### 2. Navigate to the project directory

```bash
cd Accuknox-Assessment/Ticket-Management-System
```

### 3. Run the application

Requirements:
- Python 3.x
- No additional Python packages are required. The application uses Python's built-in `sqlite3` module.

```bash
python helpdesk.py
```

The database tables will be created automatically when the application starts. The SQLite database file is generated locally.

## Application Menu

```text
===== IT HELPDESK TICKET MANAGEMENT SYSTEM =====

1. Add Employee
2. Add Technician
3. Create Support Ticket
4. View All Tickets
5. Update Ticket Status
6. Assign Technician
7. Delete Ticket
8. View Ticket Statistics
9. Exit
```

## Ticket Workflow

1. Add an employee to the system.
2. Add a technician.
3. Create a support ticket for an employee.
4. Assign a technician to the ticket.
5. Update the ticket status as work progresses.
6. View ticket statistics to monitor support activity.

## Input Validation

The application includes basic validation to:

- Prevent empty employee names and email addresses.
- Check email format.
- Prevent duplicate employee and technician email addresses.
- Restrict ticket priorities to Low, Medium and High.
- Restrict ticket statuses to Open, In Progress and Resolved.
- Check whether employee, technician, and ticket IDs exist before performing relevant operations.

## Future Improvements

- Add user authentication and role-based access.
- Add a graphical user interface.
- Generate downloadable ticket reports.
- Add ticket search and filtering.

## Author

Developed as a Python and SQLite database management project.