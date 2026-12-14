class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display_details(self):
        print("Name:", self.name)
        print("Salary:", self.salary)


class Developer(Employee):

    def __init__(self, name, salary, programming_language):
        super().__init__(name, salary)
        self.programming_language = programming_language

    def display_developer(self):
        self.display_details()
        print("Programming Language:", self.programming_language)


developer = Developer("Arun", 50000, "Python")
developer.display_developer()
