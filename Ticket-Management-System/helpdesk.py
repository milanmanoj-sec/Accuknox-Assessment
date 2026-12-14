from database import (
    create_tables,
    add_employee,
    add_technician,
    create_ticket,
    view_tickets,
    update_ticket_status,
    assign_technician,
    delete_ticket,
    ticket_report
)

def get_number(message):
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("Invalid input. Please enter a number.")

def main():

    create_tables()

    while True:

        print("\n===== IT HELPDESK TICKET MANAGEMENT SYSTEM =====")
        print("1. Add Employee")
        print("2. Add Technician")
        print("3. Create Support Ticket")
        print("4. View All Tickets")
        print("5. Update Ticket Status")
        print("6. Assign Technician")
        print("7. Delete Ticket")
        print("8. View Ticket Statistics")
        print("9. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":

            name = input("Enter employee name: ")
            email = input("Enter employee email: ")
            department = input("Enter department: ")

            add_employee(name, email, department)

        elif choice == "2":

            name = input("Enter technician name: ")
            email = input("Enter technician email: ")

            add_technician(name, email)

        elif choice == "3":

            employee_id = get_number("Enter employee ID: ")
            issue = input("Describe the issue: ")
            priority = input("Enter priority (Low/Medium/High): ")

            technician_input = input(
                "Enter technician ID (press Enter to skip): "
            ).strip()

            if technician_input:
                try:
                    technician_id = int(technician_input)
                except ValueError:
                    print("Invalid technician ID. Please enter a number.")
                    continue
            else:
                technician_id = None

            create_ticket(
                employee_id,
                issue,
                priority,
                technician_id
            )

        elif choice == "4":

            view_tickets()

        elif choice == "5":

            ticket_id = get_number("Enter ticket ID: ")
            new_status = input(
                "Enter new status (Open/In Progress/Resolved): "
            )

            update_ticket_status(ticket_id, new_status)

        elif choice == "6":

            ticket_id = get_number("Enter ticket ID: ")
            technician_id = get_number("Enter technician ID: ")

            assign_technician(ticket_id, technician_id)

        elif choice == "7":

            ticket_id = get_number("Enter ticket ID: ")

            delete_ticket(ticket_id)

        elif choice == "8":

            ticket_report()

        elif choice == "9":

            print("Exiting Helpdesk System. Goodbye!")
            break

        else:

            print("Invalid choice. Please select an option from 1 to 9.")


if __name__ == "__main__":
    main()