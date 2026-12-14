def calculate_average(total_marks, subject_count):
    try:
        return round(total_marks / subject_count, 2)

    except ZeroDivisionError:
        print("Subject count cannot be zero")
        return None

    except TypeError:
        print("Invalid input types")
        return None


print("Average:", calculate_average(420, 5))
print("Average:", calculate_average(420, 0))
