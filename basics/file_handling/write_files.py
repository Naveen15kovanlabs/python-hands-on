from pathlib import Path

file_path = Path("employee_report.txt")

employees = [
    "Arun,Engineering,45000",
    "Priya,Finance,50000",
    "Rahul,Operations,40000"
]

with file_path.open("w", encoding="utf-8") as file:
    file.write("Employee Report\n")
    file.write("================\n")

    for employee in employees:
        file.write(employee + "\n")

with file_path.open("a", encoding="utf-8") as file:
    file.write("Meena,HR,42000\n")

print("Report created:", file_path.resolve())
