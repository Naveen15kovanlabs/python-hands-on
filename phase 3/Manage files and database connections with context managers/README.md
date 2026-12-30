# Python Context Managers - File and Database Management

## Objective

Manage file resources and SQLite database connections safely
using built-in and custom Python context managers.

## Features

- File handling with the `with` statement.
- Custom context manager using `__enter__()` and `__exit__()`.
- Generator-based context manager using `contextlib`.
- SQLite database connection lifecycle management.
- Automatic transaction commit and rollback.
- Automatic resource cleanup.
- Unit testing using unittest.

## Project Structure

- context_manager.py: File context managers.
- database_manager.py: SQLite connection and transaction management.
- main.py: Application entry point.
- test_context_manager.py: Unit tests.
- data/: Generated database and report files.

## Run the Application

python main.py

## Run Unit Tests

python -m unittest -v test_context_manager.py

## Important Concepts

- `__enter__()` acquires or prepares a resource.
- `__exit__()` performs cleanup.
- `contextlib.contextmanager` creates context managers using generators.
- SQLite connection context managers commit successful transactions
  and roll back failed transactions.
- The database connection is explicitly closed after use.

## Dependencies

Python standard library only.
