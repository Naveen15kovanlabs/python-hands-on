import sqlite3

DATABASE_NAME = "employees.db"


def get_connection():
    return sqlite3.connect(DATABASE_NAME)


def create_table():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS employees (
                employee_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                age INTEGER NOT NULL,
                department TEXT NOT NULL,
                salary REAL NOT NULL
            )
        """)


def add_employee(name, age, department, salary):
    with get_connection() as connection:
        connection.execute("""
            INSERT INTO employees (name, age, department, salary)
            VALUES (?, ?, ?, ?)
        """, (name, age, department, salary))


def view_employees():
    with get_connection() as connection:
        return connection.execute(
            "SELECT * FROM employees ORDER BY employee_id"
        ).fetchall()


def search_employee(employee_id):
    with get_connection() as connection:
        return connection.execute(
            "SELECT * FROM employees WHERE employee_id = ?",
            (employee_id,)
        ).fetchone()


def update_employee(employee_id, name, age, department, salary):
    with get_connection() as connection:
        cursor = connection.execute("""
            UPDATE employees
            SET name = ?, age = ?, department = ?, salary = ?
            WHERE employee_id = ?
        """, (name, age, department, salary, employee_id))
        return cursor.rowcount > 0


def delete_employee(employee_id):
    with get_connection() as connection:
        cursor = connection.execute(
            "DELETE FROM employees WHERE employee_id = ?",
            (employee_id,)
        )
        return cursor.rowcount > 0
