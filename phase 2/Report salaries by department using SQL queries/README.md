# Employee Salary Report Using SQL Queries

## Objective
Generate employee salary reports grouped by department using Python and SQL.

## Technologies
- Python
- SQLite
- SQL

## Features
- Generate salary reports by department.
- Calculate total employee count.
- Calculate total salary.
- Calculate average salary.
- Identify minimum and maximum salaries.
- View employees belonging to a particular department.
- List available departments.

## SQL Concepts
- SELECT
- GROUP BY
- COUNT()
- SUM()
- AVG()
- MIN()
- MAX()
- ORDER BY
- WHERE
- DISTINCT

## Project Structure
- main.py - Application menu.
- database.py - Database connection and SQL queries.
- salary_report.py - Salary report generation.
- insert_mock_data.py - Sample employee records.
- employees.db - SQLite database.

## How to Run

First insert sample records:

```powershell
python insert_mock_data.py
```

Then start the application:

```powershell
python main.py
```
