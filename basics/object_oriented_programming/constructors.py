class Employee:

    def __init__(self, name, department, salary):
        self.name = name
        self.department = department
        self.salary = salary

    def display_details(self):
        print("Name:", self.name)
        print("Department:", self.department)
        print("Salary:", self.salary)


employee_one = Employee("Arun", "Engineering", 45000)
employee_two = Employee("Priya", "Finance", 50000)

employee_one.display_details()
print()
employee_two.display_details()
