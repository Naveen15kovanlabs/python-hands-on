employee_count = "125"
monthly_salary = "45000.75"
active_status = 1

employee_count = int(employee_count)
monthly_salary = float(monthly_salary)
active_status = bool(active_status)

total_salary = employee_count * monthly_salary

print("Employee Count:", employee_count)
print("Monthly Salary:", monthly_salary)
print("Active Status:", active_status)
print("Total Salary:", total_salary)

print(type(employee_count))
print(type(monthly_salary))
print(type(active_status))
