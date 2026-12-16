class Employee:

    def display_details(self):
        print("Employee:", self.name)
        print("Department:", self.department)
        print("Salary:", self.salary)


employee_one = Employee()
employee_one.name = "Arun"
employee_one.department = "Engineering"
employee_one.salary = 45000

employee_two = Employee()
employee_two.name = "Priya"
employee_two.department = "Finance"
employee_two.salary = 50000

employee_one.display_details()
print()
employee_two.display_details()
