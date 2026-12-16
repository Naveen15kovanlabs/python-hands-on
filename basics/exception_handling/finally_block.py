file_path = "employee_records.txt"
file = None

try:
    file = open(file_path, "r", encoding="utf-8")
    content = file.read()
    print(content)

except FileNotFoundError:
    print("Employee file does not exist")

finally:
    if file is not None:
        file.close()

    print("File processing completed")
