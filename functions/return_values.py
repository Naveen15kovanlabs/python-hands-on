def calculate_performance(total_tasks, completed_tasks):
    if total_tasks <= 0:
        raise ValueError("Total tasks must be greater than zero")

    percentage = completed_tasks / total_tasks * 100
    return round(percentage, 2)


def get_performance_status(percentage):
    if percentage >= 90:
        return "Excellent"
    elif percentage >= 75:
        return "Good"
    elif percentage >= 50:
        return "Average"
    else:
        return "Needs Improvement"


completion = calculate_performance(40, 34)
status = get_performance_status(completion)

print("Completion:", completion, "%")
print("Performance:", status)
