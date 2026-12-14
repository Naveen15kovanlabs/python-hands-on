employee = {
    "id": 1042,
    "name": "Arun",
    "department": "Engineering",
    "salary": 45000,
    "active": True
}

print("Employee:", employee)
print("Name:", employee["name"])
print("Salary:", employee.get("salary"))

employee["salary"] = 50000
employee["location"] = "Coimbatore"

for key, value in employee.items():
    print(key, ":", value)

print("Keys:", list(employee.keys()))
