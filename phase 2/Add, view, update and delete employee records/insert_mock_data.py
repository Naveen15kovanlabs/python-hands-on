import sqlite3

connection = sqlite3.connect("employees.db")
cursor = connection.cursor()

employees = [
    ("Arun Kumar", 24, "DevOps", 25000),
    ("Priya Sharma", 25, "Development", 30000),
    ("Rahul Raj", 23, "Testing", 22000),
    ("Divya S", 26, "Cloud", 35000),
    ("Karthik M", 27, "Networking", 28000)
]

cursor.executemany("""
    INSERT INTO employees (name, age, department, salary)
    VALUES (?, ?, ?, ?)
""", employees)

connection.commit()

print("5 mock employee records inserted successfully!")

print("\nCurrent Employee Records:")
for employee in cursor.execute("SELECT * FROM employees"):
    print(employee)

connection.close()
