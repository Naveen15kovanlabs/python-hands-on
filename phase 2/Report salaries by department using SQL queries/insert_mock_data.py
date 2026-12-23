from database import get_connection, create_table


def insert_mock_data():
    create_table()

    employees = [
        ("Arun Kumar", 24, "DevOps", 25000),
        ("Priya Sharma", 25, "Development", 30000),
        ("Rahul Raj", 23, "Testing", 22000),
        ("Divya S", 26, "Cloud", 35000),
        ("Karthik M", 27, "Networking", 28000),
        ("Vijay Kumar", 28, "DevOps", 40000),
        ("Anitha R", 24, "Development", 32000),
        ("Suresh B", 29, "Testing", 27000),
        ("Meena S", 26, "Cloud", 38000),
        ("Ramesh P", 30, "Networking", 33000)
    ]

    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.executemany("""
            INSERT INTO employees (name, age, department, salary)
            SELECT ?, ?, ?, ?
            WHERE NOT EXISTS (
                SELECT 1 FROM employees
                WHERE name = ? AND department = ?
            )
        """, [
            (*employee, employee[0], employee[2])
            for employee in employees
        ])

    print("Mock employee records inserted successfully!")


if __name__ == "__main__":
    insert_mock_data()
