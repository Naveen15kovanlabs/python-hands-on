employees = ["Arun", "Priya", "Rahul", "Meena"]

employees.append("Kumar")
employees.insert(0, "Divya")

print("Employees:", employees)
print("First Employee:", employees[0])
print("Last Employee:", employees[-1])
print("Total Employees:", len(employees))

employees.remove("Rahul")
employees.sort()

print("Updated Employees:", employees)

for employee in employees:
    print(employee)
