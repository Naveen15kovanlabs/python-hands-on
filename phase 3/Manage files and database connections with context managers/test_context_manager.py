import sqlite3
import tempfile
import unittest
from pathlib import Path

from context_manager import ManagedFile, managed_file
from database_manager import (
    database_connection,
    initialize_database,
    add_employee,
    get_employees
)


class TestFileContextManager(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.file_path = Path(self.temp_dir.name) / "test.txt"

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_custom_context_manager_writes_file(self):
        with ManagedFile(self.file_path, "w") as file:
            file.write("Context manager test")

        self.assertTrue(self.file_path.exists())
        self.assertEqual(
            self.file_path.read_text(encoding="utf-8"),
            "Context manager test"
        )

    def test_generator_context_manager_reads_file(self):
        self.file_path.write_text("Python generators", encoding="utf-8")

        with managed_file(self.file_path) as file:
            content = file.read()

        self.assertEqual(content, "Python generators")
        self.assertTrue(file.closed)

    def test_file_closes_after_exception(self):
        with self.assertRaises(ValueError):
            with ManagedFile(self.file_path, "w") as file:
                file.write("Testing cleanup")
                raise ValueError("Simulated failure")

        self.assertTrue(file.closed)


class TestDatabaseContextManager(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.db_path = Path(self.temp_dir.name) / "test.db"
        initialize_database(self.db_path)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_insert_and_read_employee(self):
        add_employee(
            self.db_path,
            "Naveen",
            "DevOps",
            35000
        )

        employees = get_employees(self.db_path)

        self.assertEqual(len(employees), 1)
        self.assertEqual(employees[0][1], "Naveen")

    def test_transaction_rollback(self):
        with self.assertRaises(sqlite3.IntegrityError):
            with database_connection(self.db_path) as connection:
                connection.execute(
                    """
                    INSERT INTO employees (name, department, salary)
                    VALUES (?, ?, ?)
                    """,
                    ("Arun", "DevOps", 30000)
                )

                # Invalid salary triggers a database constraint.
                connection.execute(
                    """
                    INSERT INTO employees (name, department, salary)
                    VALUES (?, ?, ?)
                    """,
                    ("Invalid", "Cloud", -100)
                )

        self.assertEqual(get_employees(self.db_path), [])

    def test_connection_closes_after_context(self):
        with database_connection(self.db_path) as connection:
            connection.execute("SELECT 1")

        with self.assertRaises(sqlite3.ProgrammingError):
            connection.execute("SELECT 1")


if __name__ == "__main__":
    unittest.main(verbosity=2)
