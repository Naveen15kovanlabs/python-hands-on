
from datetime import datetime

attendance_records = []

def record_attendance():
    employee = input("Enter employee name: ")

    check_in = input("Enter check-in time (HH:MM AM/PM): ")
    check_out = input("Enter check-out time (HH:MM AM/PM): ")

    try:
        date = datetime.now().strftime("%d-%m-%Y")

        start_time = datetime.strptime(check_in, "%I:%M %p")
        end_time = datetime.strptime(check_out, "%I:%M %p")

        if end_time <= start_time:
            print("Invalid! Check-out must be after check-in.")
            return

        working_hours = end_time - start_time
        total_hours = working_hours.total_seconds() / 3600

        record = {
            "Employee": employee,
            "Date": date,
            "Check-in": check_in,
            "Check-out": check_out,
            "Hours Worked": round(total_hours, 2)
        }

        attendance_records.append(record)

        print("\nAttendance recorded successfully!")
        print(f"Employee: {employee}")
        print(f"Date: {date}")
        print(f"Hours Worked: {total_hours:.2f} hours")

    except ValueError:
        print("Invalid time format! Use HH:MM AM/PM.")


def display_attendance():
    if not attendance_records:
        print("\nNo attendance records found.")
        return

    print("\n------ Attendance Report ------")

    for record in attendance_records:
        for key, value in record.items():
            print(f"{key}: {value}")
        print("-------------------------------")


while True:
    print("\n===== Attendance Management =====")
    print("1. Record Attendance")
    print("2. View Attendance")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        record_attendance()

    elif choice == "2":
        display_attendance()

    elif choice == "3":
        print("Exiting Attendance System.")
        break

    else:
        print("Invalid choice! Try again.")
