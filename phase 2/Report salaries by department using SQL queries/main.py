from database import create_table, get_departments
from salary_report import (
    display_salary_report,
    display_department_details
)


def main():
    create_table()

    while True:
        print("\n========== EMPLOYEE SALARY REPORT SYSTEM ==========")
        print("1. Generate Department Salary Report")
        print("2. View Employees by Department")
        print("3. View Available Departments")
        print("4. Exit")
        print("===================================================")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            display_salary_report()

        elif choice == "2":
            display_department_details()

        elif choice == "3":
            departments = get_departments()

            print("\nAvailable Departments:")

            if departments:
                for department in departments:
                    print(f"- {department}")
            else:
                print("No departments found.")

        elif choice == "4":
            print("\nExiting Salary Report System.")
            break

        else:
            print("\nInvalid choice. Please select 1 to 4.")


if __name__ == "__main__":
    main()
