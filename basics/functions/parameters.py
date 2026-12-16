def calculate_salary(basic_salary, bonus=5000, allowance=2000):
    total_salary = basic_salary + bonus + allowance
    return total_salary


salary_one = calculate_salary(30000)
salary_two = calculate_salary(40000, 8000)
salary_three = calculate_salary(45000, allowance=5000)

print("Salary One:", salary_one)
print("Salary Two:", salary_two)
print("Salary Three:", salary_three)
