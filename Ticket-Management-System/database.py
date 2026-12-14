import sqlite3

def connect_db():
    connection = sqlite3.connect("helpdesk.db")
    connection.execute("PRAGMA foreign_keys = ON")
    return connection

def valid_email(email):
    return "@" in email and "." in email

def create_tables():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            employee_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            department TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS technicians (
            technician_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tickets (
            ticket_id INTEGER PRIMARY KEY AUTOINCREMENT,
            employee_id INTEGER NOT NULL,
            technician_id INTEGER,
            issue TEXT NOT NULL,
            priority TEXT NOT NULL,
            status TEXT DEFAULT 'Open',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (employee_id) REFERENCES employees(employee_id),
            FOREIGN KEY (technician_id) REFERENCES technicians(technician_id)
        )
    """)

    connection.commit()
    connection.close()

    print("Database and tables created successfully.")

def add_employee(name, email, department):

    if not name.strip() or not email.strip():
        print("Error: Name and email cannot be empty.")
        return

    if not valid_email(email):
        print("Error: Enter a valid email address.")
        return

    connection = connect_db()
    cursor = connection.cursor()

    try:
        cursor.execute(
            "INSERT INTO employees (name, email, department) VALUES (?, ?, ?)",
            (name, email, department)
        )

        connection.commit()
        print("Employee added successfully.")

    except sqlite3.IntegrityError:
        print("Error: This email address is already registered.")

    finally:
        connection.close()

def add_technician(name, email):

    if not name.strip() or not email.strip():
        print("Error: Name and email cannot be empty.")
        return

    if not valid_email(email):
        print("Error: Enter a valid email address.")
        return

    connection = connect_db()
    cursor = connection.cursor()

    try:
        cursor.execute(
            "INSERT INTO technicians (name, email) VALUES (?, ?)",
            (name, email)
        )

        connection.commit()
        print("Technician added successfully.")

    except sqlite3.IntegrityError:
        print("Error: This email address is already registered.")

    finally:
        connection.close()

def create_ticket(employee_id, issue, priority, technician_id=None):

    if not issue.strip():
        print("Error: Issue description cannot be empty.")
        return

    priority = priority.strip().title()
    allowed_priorities = ["Low", "Medium", "High"]

    if priority not in allowed_priorities:
        print("Invalid priority. Choose Low, Medium or High.")
        return

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT employee_id FROM employees WHERE employee_id = ?",
        (employee_id,)
    )

    if cursor.fetchone() is None:
        print("Employee ID does not exist.")
        connection.close()
        return

    if technician_id is not None:
        cursor.execute(
            "SELECT technician_id FROM technicians WHERE technician_id = ?",
            (technician_id,)
        )

        if cursor.fetchone() is None:
            print("Technician ID does not exist.")
            connection.close()
            return

    cursor.execute("""
        INSERT INTO tickets
        (employee_id, technician_id, issue, priority)
        VALUES (?, ?, ?, ?)
    """, (employee_id, technician_id, issue, priority))

    connection.commit()
    connection.close()

    print("Support ticket created successfully.")

def view_tickets():

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            tickets.ticket_id,
            employees.name,
            tickets.issue,
            tickets.priority,
            tickets.status,
            technicians.name
        FROM tickets
        JOIN employees
            ON tickets.employee_id = employees.employee_id
        LEFT JOIN technicians
            ON tickets.technician_id = technicians.technician_id
    """)

    tickets = cursor.fetchall()
    connection.close()

    if not tickets:
        print("No support tickets found.")
        return

    print("\n===== SUPPORT TICKETS =====")

    for ticket in tickets:
        print(
            f"\nTicket ID: {ticket[0]}"
            f"\nEmployee: {ticket[1]}"
            f"\nIssue: {ticket[2]}"
            f"\nPriority: {ticket[3]}"
            f"\nStatus: {ticket[4]}"
            f"\nTechnician: {ticket[5] or 'Not Assigned'}"
        )

def update_ticket_status(ticket_id, new_status):

    new_status = new_status.strip().title()
    allowed_statuses = ["Open", "In Progress", "Resolved"]

    if new_status not in allowed_statuses:
        print("Invalid status. Choose Open, In Progress or Resolved.")
        return

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT ticket_id FROM tickets WHERE ticket_id = ?",
        (ticket_id,)
    )

    if cursor.fetchone() is None:
        print("Ticket ID does not exist.")
        connection.close()
        return

    cursor.execute(
        "UPDATE tickets SET status = ? WHERE ticket_id = ?",
        (new_status, ticket_id)
    )

    connection.commit()
    connection.close()

    print("Ticket status updated successfully.")

def assign_technician(ticket_id, technician_id):

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT ticket_id FROM tickets WHERE ticket_id = ?",
        (ticket_id,)
    )

    if cursor.fetchone() is None:
        print("Ticket ID does not exist.")
        connection.close()
        return

    cursor.execute(
        "SELECT technician_id FROM technicians WHERE technician_id = ?",
        (technician_id,)
    )

    if cursor.fetchone() is None:
        print("Technician ID does not exist.")
        connection.close()
        return

    cursor.execute(
        "UPDATE tickets SET technician_id = ? WHERE ticket_id = ?",
        (technician_id, ticket_id)
    )

    connection.commit()
    connection.close()

    print("Technician assigned successfully.")

def delete_ticket(ticket_id):

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT ticket_id FROM tickets WHERE ticket_id = ?",
        (ticket_id,)
    )

    if cursor.fetchone() is None:
        print("Ticket ID does not exist.")
        connection.close()
        return

    cursor.execute(
        "DELETE FROM tickets WHERE ticket_id = ?",
        (ticket_id,)
    )

    connection.commit()
    connection.close()

    print("Ticket deleted successfully.")

def ticket_report():

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM tickets")
    total = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM tickets WHERE status = 'Open'"
    )
    open_tickets = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM tickets WHERE status = 'In Progress'"
    )
    in_progress = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM tickets WHERE status = 'Resolved'"
    )
    resolved = cursor.fetchone()[0]

    connection.close()

    print("\n===== TICKET STATISTICS =====")
    print("Total Tickets:", total)
    print("Open Tickets:", open_tickets)
    print("In Progress:", in_progress)
    print("Resolved:", resolved)