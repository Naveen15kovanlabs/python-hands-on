employee_ids = [101, 102, 103, 104, 105]
target_id = 103

for employee_id in employee_ids:
    print("Checking:", employee_id)

    if employee_id == target_id:
        print("Employee found")
        break

print("Search completed")
