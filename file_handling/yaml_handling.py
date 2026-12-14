import yaml

employee = {
    "id": 1042,
    "name": "Arun",
    "department": "Engineering",
    "skills": ["Python", "SQL", "Linux"],
    "active": True
}

with open("employee.yaml", "w", encoding="utf-8") as file:
    yaml.safe_dump(employee, file, sort_keys=False)

with open("employee.yaml", "r", encoding="utf-8") as file:
    loaded_employee = yaml.safe_load(file)

print("Name:", loaded_employee["name"])
print("Department:", loaded_employee["department"])
print("Skills:", loaded_employee["skills"])
