
import re

def validate_email():
    email = input("Enter email address: ")

    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

    if re.match(pattern, email):
        print("Valid email address!")
    else:
        print("Invalid email address!")


def validate_mobile():
    mobile = input("Enter 10-digit mobile number: ")

    pattern = r'^[6-9][0-9]{9}$'

    if re.match(pattern, mobile):
        print("Valid mobile number!")
    else:
        print("Invalid mobile number!")


def validate_password():
    password = input("Enter password: ")

    pattern = r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$'

    if re.match(pattern, password):
        print("Strong password!")
    else:
        print("Invalid password!")
        print("Password must contain:")
        print("- At least 8 characters")
        print("- One uppercase letter")
        print("- One lowercase letter")
        print("- One digit")
        print("- One special character (@$!%*?&)")


while True:
    print("\n===== REGEX VALIDATION =====")
    print("1. Validate Email")
    print("2. Validate Mobile Number")
    print("3. Validate Password")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        validate_email()

    elif choice == "2":
        validate_mobile()

    elif choice == "3":
        validate_password()

    elif choice == "4":
        print("Exiting Validation Program.")
        break

    else:
        print("Invalid choice! Try again.")
