def register_employee(name, age, salary):
    if not name.strip():
        raise ValueError("Employee name cannot be empty")

    if age < 18:
        raise ValueError("Employee must be at least 18 years old")

    if salary <= 0:
        raise ValueError("Salary must be greater than zero")

    return {
        "name": name,
        "age": age,
        "salary": salary
    }


try:
    employee = register_employee("Arun", 25, 45000)
    print("Registration Successful:", employee)

except ValueError as error:
    print("Registration Failed:", error)
