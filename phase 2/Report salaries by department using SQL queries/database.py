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


def get_salary_report():
    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                department,
                COUNT(*) AS total_employees,
                SUM(salary) AS total_salary,
                AVG(salary) AS average_salary,
                MIN(salary) AS minimum_salary,
                MAX(salary) AS maximum_salary
            FROM employees
            GROUP BY department
            ORDER BY department
        """)

        return cursor.fetchall()


def get_department_employees(department):
    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT employee_id, name, department, salary
            FROM employees
            WHERE department = ?
            ORDER BY salary DESC
        """, (department,))

        return cursor.fetchall()


def get_departments():
    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT DISTINCT department
            FROM employees
            ORDER BY department
        """)

        return [row[0] for row in cursor.fetchall()]
