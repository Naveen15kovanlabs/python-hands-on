import json
from pathlib import Path

employee = {
    "id": 1042,
    "name": "Arun",
    "department": "Engineering",
    "skills": ["Python", "SQL", "Linux"],
    "active": True
}

file_path = Path("employee.json")

with file_path.open("w", encoding="utf-8") as file:
    json.dump(employee, file, indent=4)

with file_path.open("r", encoding="utf-8") as file:
    loaded_employee = json.load(file)

print("Name:", loaded_employee["name"])
print("Department:", loaded_employee["department"])
print("Skills:", loaded_employee["skills"])

loaded_employee["skills"].append("Git")
print(json.dumps(loaded_employee, indent=4))
