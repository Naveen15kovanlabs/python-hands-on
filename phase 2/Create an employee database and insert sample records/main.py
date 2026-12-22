import json
import logging
from pathlib import Path

from database import EmployeeDatabase


BASE_DIR = Path(__file__).resolve().parent

with open(BASE_DIR / "config.json", "r", encoding="utf-8-sig") as file:
    config = json.load(file)

logging.basicConfig(
    filename=BASE_DIR / config["log_file"],
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

employees = [
    (1, "Naveen", "naveen@example.com", "Engineering", "Software Intern", 10000, "2026-11-02"),
    (2, "Arun", "arun@example.com", "IT", "System Administrator", 25000, "2025-06-15"),
    (3, "Kumar", "kumar@example.com", "HR", "HR Executive", 22000, "2024-08-10"),
    (4, "Priya", "priya@example.com", "Finance", "Accountant", 28000, "2025-01-20"),
    (5, "Rahul", "rahul@example.com", "Engineering", "Python Developer", 35000, "2024-12-05")
]


def main():
    database_path = BASE_DIR / config["database_file"]
    db = EmployeeDatabase(database_path)

    try:
        db.connect()
        db.create_table()
        db.insert_employees(employees)

        records = db.fetch_employees()

        print("\nEmployee Records")
        print("-" * 100)

        for employee in records:
            print(
                f"ID: {employee['employee_id']} | "
                f"Name: {employee['name']} | "
                f"Email: {employee['email']} | "
                f"Department: {employee['department']} | "
                f"Designation: {employee['designation']} | "
                f"Salary: {employee['salary']} | "
                f"Joining Date: {employee['joining_date']}"
            )

        logging.info("Employee database process completed successfully.")
        print(f"\nTotal employees in database: {len(records)}")

    except Exception as error:
        logging.exception("Employee database process failed.")
        print(f"Error: {error}")

    finally:
        db.close()


if __name__ == "__main__":
    main()

