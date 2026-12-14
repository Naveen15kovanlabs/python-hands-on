employees = [
    ("Arun", 45000),
    ("Priya", 52000),
    ("Rahul", 38000),
    ("Meena", 48000)
]

sorted_employees = sorted(
    employees,
    key=lambda employee: employee[1],
    reverse=True
)

for name, salary in sorted_employees:
    print(name, salary)

numbers = [12, 25, 30, 45, 50, 65]

squared = list(map(lambda number: number ** 2, numbers))
even_numbers = list(filter(lambda number: number % 2 == 0, numbers))

print("Squared:", squared)
print("Even:", even_numbers)
