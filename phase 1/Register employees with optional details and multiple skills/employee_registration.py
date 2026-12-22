# Employee Registration using *args and **kwargs

# Employee registration function
def register_employee(name, employee_id, *skills, **details):

    employee = {
        "name": name,
        "employee_id": employee_id,
        "skills": skills,
        "additional_details": details
    }

    return employee


# Register Employee 1
employee1 = register_employee(
    "Naveen",
    "EMP001",
    "AWS",
    "Docker",
    "Kubernetes",
    "Terraform",
    department="DevOps",
    experience=1,
    location="Coimbatore",
    designation="DevOps Engineer"
)

# Register Employee 2
employee2 = register_employee(
    "Arun",
    "EMP002",
    "Python",
    "Java",
    department="Development",
    location="Chennai"
)

# Register Employee 3
employee3 = register_employee(
    "Priya",
    "EMP003",
    "Selenium",
    "Python",
    "API Testing",
    "SQL",
    department="Testing",
    experience=2,
    designation="QA Engineer"
)

# Store all employee records
employees = [employee1, employee2, employee3]


# Display employee information
print("\n========== EMPLOYEE REGISTRATION DETAILS ==========")

for employee in employees:

    print("\n-----------------------------------")
    print(f"Employee Name : {employee['name']}")
    print(f"Employee ID   : {employee['employee_id']}")

    print("\nSkills:")
    for skill in employee["skills"]:
        print(f"- {skill}")

    print("\nAdditional Details:")
    if employee["additional_details"]:
        for key, value in employee["additional_details"].items():
            print(f"{key.capitalize()} : {value}")
    else:
        print("No additional details provided.")

    print("-----------------------------------")


# Display total registered employees
print(f"\nTotal Registered Employees: {len(employees)}")
