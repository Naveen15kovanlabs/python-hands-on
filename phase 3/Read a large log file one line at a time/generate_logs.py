import random
from pathlib import Path
from datetime import datetime, timedelta


def generate_logs(output_file="sample_app.log", total_records=10000):

    levels = ["INFO", "WARNING", "ERROR", "DEBUG"]

    messages = {
        "INFO": ["Application started", "Request processed", "Database connected"],
        "WARNING": ["High memory usage", "Slow API response", "Connection retry"],
        "ERROR": ["Database failed", "Request failed", "Service unavailable"],
        "DEBUG": ["Processing payload", "Cache lookup", "Health check"]
    }

    output = Path(output_file)
    output.parent.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now()

    with output.open("w", encoding="utf-8") as file:
        for index in range(total_records):
            level = random.choice(levels)
            current_time = timestamp + timedelta(seconds=index)

            file.write(
                f"{current_time.isoformat()} | {level} | "
                f"{random.choice(messages[level])}\n"
            )

    print(f"Generated {total_records} records: {output}")


if __name__ == "__main__":
    generate_logs()
