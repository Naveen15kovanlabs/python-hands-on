import argparse
from pathlib import Path
from datetime import datetime


VALID_LEVELS = ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]


def parse_arguments():
    parser = argparse.ArgumentParser(
        description="A command-line tool for filtering application logs."
    )

    parser.add_argument(
        "--file",
        required=True,
        help="Path to the log file"
    )

    parser.add_argument(
        "--level",
        choices=VALID_LEVELS,
        help="Filter logs by severity level"
    )

    parser.add_argument(
        "--search",
        help="Search logs using a keyword"
    )

    parser.add_argument(
        "--date",
        help="Filter logs by date (YYYY-MM-DD)"
    )

    parser.add_argument(
        "--output",
        help="Save filtered results to an output file"
    )

    return parser.parse_args()


def validate_date(date_string):
    try:
        datetime.strptime(date_string, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def filter_logs(log_lines, args):
    filtered = []

    for line in log_lines:
        if args.level and f"| {args.level} |" not in line:
            continue

        if args.search and args.search.lower() not in line.lower():
            continue

        if args.date and not line.startswith(args.date):
            continue

        filtered.append(line)

    return filtered


def main():
    args = parse_arguments()
    log_file = Path(args.file)

    if not log_file.is_file():
        print(f"Error: Log file not found: {log_file}")
        return

    if args.date and not validate_date(args.date):
        print("Error: Invalid date format. Use YYYY-MM-DD.")
        return

    try:
        with log_file.open("r", encoding="utf-8") as file:
            log_lines = file.readlines()

        results = filter_logs(log_lines, args)

        print("\nLOG FILTER RESULTS")
        print("=" * 65)

        if results:
            for line in results:
                print(line.rstrip())
        else:
            print("No matching log entries found.")

        print("=" * 65)
        print(f"Total log entries : {len(log_lines)}")
        print(f"Matching entries  : {len(results)}")

        if args.output:
            output_file = Path(args.output)
            output_file.parent.mkdir(parents=True, exist_ok=True)

            with output_file.open("w", encoding="utf-8") as file:
                file.writelines(results)

            print(f"Results saved to  : {output_file}")

    except OSError as error:
        print(f"File operation error: {error}")


if __name__ == "__main__":
    main()
