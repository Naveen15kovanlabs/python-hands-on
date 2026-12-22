# Employee Registration using *args and **kwargs

## Overview
Worked on creating an employee registration program using *args and **kwargs in Python. Registered employees with multiple skills and different optional details using a single function.

## Concepts Covered

### 1. *args
Used *args to accept multiple skills while registering employees.

- Allows passing different numbers of skills.
- Collects positional arguments into a tuple.
- Used to handle employee skills without fixing the number of skills.

### 2. **kwargs
Used **kwargs to accept optional employee details.

- Allows passing different additional details.
- Collects keyword arguments into a dictionary.
- Used for department, experience, location and designation.

### 3. Functions
Created a reusable employee registration function to register multiple employees with different information.

### 4. Dictionaries
Used dictionaries to store employee information in key-value format.

### 5. Tuples
Used the tuple collected by *args to store multiple employee skills.

### 6. Loops
Used for loops to display employee skills and additional details.

## Pros
- Accepts different numbers of arguments.
- Makes functions reusable.
- Handles optional information easily.
- Reduces the need for separate functions.

## Cons
- Too many arguments can make data difficult to manage.
- It is important to pass positional and keyword arguments in the correct order.
- Large amounts of optional information can make the function harder to understand.

## How to Run

```bash
python employee_registration.py
```

## Outcome
Successfully implemented *args and **kwargs to register employees with multiple skills and optional details using a single reusable function.
