from database import (
    create_table, add_employee, view_employees,
    search_employee, update_employee, delete_employee
)
from employee import get_employee_details


def display_employees(employees):
    if not employees:
        print("\nNo employee records found.")
        return

    print("\n" + "-" * 75)
    print(f"{'ID':<8}{'Name':<20}{'Age':<8}{'Department':<20}{'Salary':<12}")
    print("-" * 75)

    for emp in employees:
        print(
            f"{emp[0]:<8}{emp[1]:<20}{emp[2]:<8}"
            f"{emp[3]:<20}{emp[4]:<12.2f}"
        )

    print("-" * 75)


def add_new_employee():
    try:
        details = get_employee_details()
        add_employee(*details)
        print("\nEmployee added successfully!")
    except ValueError as error:
        print(f"\nInvalid input: {error}")


def show_employees():
    display_employees(view_employees())


def find_employee():
    try:
        employee_id = int(input("Enter employee ID: "))
        employee = search_employee(employee_id)
        display_employees([employee] if employee else [])
    except ValueError:
        print("Please enter a valid employee ID.")


def edit_employee():
    try:
        employee_id = int(input("Enter employee ID to update: "))

        if not search_employee(employee_id):
            print("Employee not found.")
            return

        print("\nEnter updated details:")
        details = get_employee_details()

        if update_employee(employee_id, *details):
            print("Employee updated successfully!")

    except ValueError as error:
        print(f"Invalid input: {error}")


def remove_employee():
    try:
        employee_id = int(input("Enter employee ID to delete: "))
        employee = search_employee(employee_id)

        if not employee:
            print("Employee not found.")
            return

        display_employees([employee])

        confirm = input("Confirm deletion? (yes/no): ").strip().lower()

        if confirm == "yes":
            delete_employee(employee_id)
            print("Employee deleted successfully!")
        else:
            print("Deletion cancelled.")

    except ValueError:
        print("Please enter a valid employee ID.")


def main():
    create_table()

    while True:
        print("\n========== EMPLOYEE MANAGEMENT SYSTEM ==========")
        print("1. Add Employee")
        print("2. View All Employees")
        print("3. Search Employee")
        print("4. Update Employee")
        print("5. Delete Employee")
        print("6. Exit")
        print("================================================")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_new_employee()
        elif choice == "2":
            show_employees()
        elif choice == "3":
            find_employee()
        elif choice == "4":
            edit_employee()
        elif choice == "5":
            remove_employee()
        elif choice == "6":
            print("Exiting application.")
            break
        else:
            print("Invalid choice. Select 1 to 6.")


if __name__ == "__main__":
    main()
