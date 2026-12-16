from functools import reduce

# Employee Records
employees = [
    {"name": "Naveen", "department": "DevOps", "salary": 35000, "active": True},
    {"name": "Arun", "department": "HR", "salary": 25000, "active": False},
    {"name": "Priya", "department": "IT", "salary": 40000, "active": True},
    {"name": "Kumar", "department": "DevOps", "salary": 30000, "active": True},
    {"name": "Rahul", "department": "HR", "salary": 28000, "active": False}
]

# 1. FILTER - Get only active employees
active_employees = list(
    filter(lambda emp: emp["active"], employees)
)

# 2. MAP - Calculate 10% salary raise for active employees
updated_employees = list(
    map(
        lambda emp: {
            **emp,
            "new_salary": emp["salary"] * 1.10
        },
        active_employees
    )
)

# 3. REDUCE - Calculate total original salary of active employees
total_original_salary = reduce(
    lambda total, emp: total + emp["salary"],
    active_employees,
    0
)

# 4. REDUCE - Calculate total salary after the raise
total_updated_salary = reduce(
    lambda total, emp: total + emp["new_salary"],
    updated_employees,
    0
)

# Display Results
print("\n========== ALL EMPLOYEE RECORDS ==========")
for emp in employees:
    print(emp)

print("\n========== ACTIVE EMPLOYEES ==========")
for emp in active_employees:
    print(emp)

print("\n========== SALARY AFTER 10% RAISE ==========")
for emp in updated_employees:
    print(
        f"Name: {emp['name']} | "
        f"Department: {emp['department']} | "
        f"Original Salary: Rs.{emp['salary']:,.2f} | "
        f"New Salary: Rs.{emp['new_salary']:,.2f}"
    )

print("\n========== TOTAL SALARY SUMMARY ==========")
print(f"Total Original Salary : Rs.{total_original_salary:,.2f}")
print(f"Total Salary After Raise : Rs.{total_updated_salary:,.2f}")
print(f"Total Salary Increase : Rs.{total_updated_salary - total_original_salary:,.2f}")
