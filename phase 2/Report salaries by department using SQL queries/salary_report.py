from database import get_salary_report, get_department_employees


def display_salary_report():
    reports = get_salary_report()

    print("\n========== SALARY REPORT BY DEPARTMENT ==========")

    if not reports:
        print("No employee records found.")
        return

    print("-" * 100)
    print(
        f"{'Department':<18}"
        f"{'Employees':<12}"
        f"{'Total Salary':<17}"
        f"{'Average Salary':<18}"
        f"{'Minimum':<15}"
        f"{'Maximum':<15}"
    )
    print("-" * 100)

    for row in reports:
        department, count, total, average, minimum, maximum = row

        print(
            f"{department:<18}"
            f"{count:<12}"
            f"{total:<17.2f}"
            f"{average:<18.2f}"
            f"{minimum:<15.2f}"
            f"{maximum:<15.2f}"
        )

    print("-" * 100)


def display_department_details():
    department = input("\nEnter department name: ").strip()

    if not department:
        print("Department name cannot be empty.")
        return

    employees = get_department_employees(department)

    if not employees:
        print("No employees found in this department.")
        return

    print(f"\nEmployees in {department}:")
    print("-" * 65)
    print(f"{'ID':<8}{'Name':<25}{'Department':<17}{'Salary':<15}")
    print("-" * 65)

    for employee in employees:
        employee_id, name, dept, salary = employee

        print(
            f"{employee_id:<8}"
            f"{name:<25}"
            f"{dept:<17}"
            f"{salary:<15.2f}"
        )

    print("-" * 65)
