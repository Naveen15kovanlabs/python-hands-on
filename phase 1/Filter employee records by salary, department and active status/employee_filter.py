# Employee Records Filtering using Python Comprehensions

employees = [
    {"name": "Naveen", "department": "DevOps", "salary": 35000, "active": True},
    {"name": "Arun", "department": "HR", "salary": 25000, "active": True},
    {"name": "Kumar", "department": "DevOps", "salary": 45000, "active": False},
    {"name": "Priya", "department": "IT", "salary": 40000, "active": True},
    {"name": "Rahul", "department": "IT", "salary": 20000, "active": False},
    {"name": "Divya", "department": "HR", "salary": 32000, "active": True},
]

# 1. List Comprehension - Filter employees by salary
high_salary = [
    emp for emp in employees
    if emp["salary"] > 30000
]

# 2. List Comprehension - Filter employees by department
devops_employees = [
    emp for emp in employees
    if emp["department"] == "DevOps"
]

# 3. List Comprehension - Filter active employees
active_employees = [
    emp for emp in employees
    if emp["active"] is True
]

# 4. Combined Filtering - Active DevOps employees earning above 30000
filtered_employees = [
    emp for emp in employees
    if emp["salary"] > 30000
    and emp["department"] == "DevOps"
    and emp["active"] is True
]

# 5. Dictionary Comprehension - Employee name and salary mapping
employee_salaries = {
    emp["name"]: emp["salary"]
    for emp in employees
}

# 6. Set Comprehension - Get unique department names
departments = {
    emp["department"]
    for emp in employees
}

# Display Results
print("\n========== EMPLOYEE RECORDS ==========")
for emp in employees:
    print(emp)

print("\n========== HIGH SALARY EMPLOYEES ==========")
for emp in high_salary:
    print(emp)

print("\n========== DEVOPS EMPLOYEES ==========")
for emp in devops_employees:
    print(emp)

print("\n========== ACTIVE EMPLOYEES ==========")
for emp in active_employees:
    print(emp)

print("\n========== COMBINED FILTER ==========")
for emp in filtered_employees:
    print(emp)

print("\n========== EMPLOYEE SALARY MAPPING ==========")
print(employee_salaries)

print("\n========== UNIQUE DEPARTMENTS ==========")
print(departments)
