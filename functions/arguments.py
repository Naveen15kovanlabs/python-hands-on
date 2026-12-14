def create_employee(name, department, salary):
    print("Name:", name)
    print("Department:", department)
    print("Salary:", salary)


create_employee("Arun", "Engineering", 45000)

create_employee(
    name="Priya",
    department="Finance",
    salary=50000
)

employee_details = ["Rahul", "Operations", 40000]
create_employee(*employee_details)

additional_details = {
    "name": "Meena",
    "department": "HR",
    "salary": 42000
}

create_employee(**additional_details)
