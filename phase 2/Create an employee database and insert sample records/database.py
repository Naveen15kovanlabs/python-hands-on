import sqlite3
from pathlib import Path


class EmployeeDatabase:
    def __init__(self, database_path):
        self.database_path = database_path
        self.connection = None

    def connect(self):
        self.connection = sqlite3.connect(self.database_path)
        self.connection.row_factory = sqlite3.Row
        print("Database connected successfully.")

    def create_table(self):
        query = """
        CREATE TABLE IF NOT EXISTS employees (
            employee_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            department TEXT NOT NULL,
            designation TEXT NOT NULL,
            salary REAL NOT NULL CHECK (salary >= 0),
            joining_date TEXT NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
        """
        self.connection.execute(query)
        self.connection.commit()
        print("Employees table created successfully.")

    def insert_employees(self, employees):
        query = """
        INSERT OR IGNORE INTO employees
        (employee_id, name, email, department, designation, salary, joining_date)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """
        self.connection.executemany(query, employees)
        self.connection.commit()
        print(f"Sample records processed: {len(employees)}")

    def fetch_employees(self):
        cursor = self.connection.execute(
            "SELECT * FROM employees ORDER BY employee_id"
        )
        return cursor.fetchall()

    def close(self):
        if self.connection:
            self.connection.close()
            print("Database connection closed.")
