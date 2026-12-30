from pathlib import Path

from context_manager import read_file, write_file
from database_manager import (
    initialize_database,
    add_employee,
    get_employees
)


BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

DB_PATH = DATA_DIR / "employees.db"
REPORT_PATH = DATA_DIR / "employee_report.txt"


def main():
    print("\n=== Context Managers Demonstration ===")

    # File management
    write_file(
        REPORT_PATH,
        "Employee Management Report\n"
        "Generated using Python context managers.\n"
    )

    report = read_file(REPORT_PATH)
    print("\nFile content:")
    print(report)

    # Database management
    initialize_database(DB_PATH)

    employees = get_employees(DB_PATH)

    if not employees:
        add_employee(DB_PATH, "Arun", "DevOps", 35000)
        add_employee(DB_PATH, "Priya", "Cloud", 40000)
        add_employee(DB_PATH, "Karthik", "Platform", 45000)

    print("Employee records:")

    for employee in get_employees(DB_PATH):
        print(employee)

    print("\nAll operations completed successfully.")


if __name__ == "__main__":
    main()
