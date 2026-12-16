# Calculate Raises and Total Salaries for Active Employees

## Overview
Worked on using map(), filter() and reduce() in Python to process employee salary records. Filtered active employees, calculated salary raises and found the total salary before and after the raise.

## Concepts Covered

### 1. filter()
Used to filter employee records based on active status.

- Selected only employees whose active status is True.
- Excluded inactive employees from salary calculations.

### 2. map()
Used to calculate a 10% salary increase for active employees.

- Applied the salary increase to each active employee.
- Used lambda to perform the calculation.
- Created updated employee records with their new salaries.

### 3. reduce()
Used to calculate the total salary of active employees.

- Calculated total salary before the raise.
- Calculated total salary after the raise.
- Combined multiple salary values into a single result.

### 4. Lambda Function
Used lambda functions with map(), filter() and reduce() to perform operations without defining separate functions.

### 5. functools Module
Imported reduce() from the functools module because it is not a built-in function.

## Pros
- Reduces repetitive code.
- Makes data transformation and filtering easier.
- Useful for processing employee records.
- Helps perform aggregation operations.

## Cons
- Complex lambda expressions can be difficult to read.
- reduce() requires an additional import.
- Debugging chained operations can be difficult.

## How to Run

```bash
python employee_salary.py
```

## Outcome
Successfully used map(), filter() and reduce() to filter active employees, calculate salary raises and find total salaries before and after the raise.
