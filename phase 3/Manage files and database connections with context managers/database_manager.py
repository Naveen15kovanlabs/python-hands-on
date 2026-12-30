import sqlite3
from contextlib import contextmanager
from pathlib import Path


@contextmanager
def database_connection(db_path):
    """
    Manage SQLite connection lifecycle.

    Successful operations are committed.
    Failed operations are rolled back.
    Connections are always closed.
    """

    db_path = Path(db_path)
    db_path.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(db_path)

    try:
        with connection:
            yield connection
    finally:
        connection.close()


def initialize_database(db_path):
    with database_connection(db_path) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS employees (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                department TEXT NOT NULL,
                salary REAL NOT NULL CHECK (salary >= 0)
            )
        """)


def add_employee(db_path, name, department, salary):
    with database_connection(db_path) as connection:
        cursor = connection.execute(
            """
            INSERT INTO employees (name, department, salary)
            VALUES (?, ?, ?)
            """,
            (name, department, salary)
        )

        return cursor.lastrowid


def get_employees(db_path):
    with database_connection(db_path) as connection:
        cursor = connection.execute(
            """
            SELECT id, name, department, salary
            FROM employees
            ORDER BY id
            """
        )

        return cursor.fetchall()


def delete_employee(db_path, employee_id):
    with database_connection(db_path) as connection:
        connection.execute(
            "DELETE FROM employees WHERE id = ?",
            (employee_id,)
        )
