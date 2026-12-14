employee_name = "Arun"
department = "Engineering"
salary = 45000.50
experience = 3

print(f"Employee: {employee_name}")
print(f"Department: {department}")
print(f"Salary: Rs. {salary:,.2f}")
print(f"Experience: {experience} years")

message = "{} works in {} with a salary of Rs. {:.2f}"
print(message.format(employee_name, department, salary))
