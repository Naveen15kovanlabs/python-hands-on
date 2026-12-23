def get_employee_details():
    name = input("Enter employee name: ").strip()
    if not name:
        raise ValueError("Name cannot be empty.")

    age = int(input("Enter employee age: "))
    if age <= 0:
        raise ValueError("Age must be greater than zero.")

    department = input("Enter department: ").strip()
    if not department:
        raise ValueError("Department cannot be empty.")

    salary = float(input("Enter employee salary: "))
    if salary < 0:
        raise ValueError("Salary cannot be negative.")

    return name, age, department, salary
