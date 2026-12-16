from pathlib import Path

file_path = Path("employee_records.txt")

if not file_path.exists():
    file_path.write_text(
        "Arun,Engineering,45000\nPriya,Finance,50000\nRahul,Operations,40000\n",
        encoding="utf-8"
    )

with file_path.open("r", encoding="utf-8") as file:
    content = file.read()

print("File Contents:")
print(content)

with file_path.open("r", encoding="utf-8") as file:
    for line_number, line in enumerate(file, start=1):
        print(line_number, line.strip())
