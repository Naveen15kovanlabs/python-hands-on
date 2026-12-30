from pathlib import Path
from collections import Counter


def read_log_lines(file_path):
    """Stream log records one line at a time."""

    path = Path(file_path)

    if not path.is_file():
        raise FileNotFoundError(f"Log file not found: {path}")

    with path.open("r", encoding="utf-8", errors="replace") as file:
        for line_number, line in enumerate(file, start=1):
            yield line_number, line.rstrip("\r\n")


def filter_log_lines(file_path, level):
    """Filter log records by severity."""

    target = level.upper()

    for line_number, line in read_log_lines(file_path):
        if f"| {target} |" in line.upper():
            yield line_number, line


def analyze_log_file(file_path):
    """Calculate log statistics using streaming."""

    counts = Counter()
    total_lines = 0

    for _, line in read_log_lines(file_path):
        total_lines += 1

        for level in ("INFO", "WARNING", "ERROR", "DEBUG"):
            if f"| {level} |" in line.upper():
                counts[level] += 1
                break

    return {
        "total_lines": total_lines,
        "info": counts["INFO"],
        "warning": counts["WARNING"],
        "error": counts["ERROR"],
        "debug": counts["DEBUG"]
    }


def process_log_file(file_path, level=None, limit=None):
    """Display log records with optional filtering."""

    records = (
        filter_log_lines(file_path, level)
        if level
        else read_log_lines(file_path)
    )

    processed = 0

    for line_number, line in records:
        if limit is not None and processed >= limit:
            break

        print(f"{line_number}: {line}")
        processed += 1

    return processed


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="Memory-efficient log file reader"
    )

    parser.add_argument("file")
    parser.add_argument(
        "--level",
        choices=["INFO", "WARNING", "ERROR", "DEBUG"]
    )
    parser.add_argument("--limit", type=int)
    parser.add_argument("--stats", action="store_true")

    args = parser.parse_args()

    try:
        if args.limit is not None and args.limit < 0:
            parser.error("--limit cannot be negative")

        if args.stats:
            print(analyze_log_file(args.file))
        else:
            count = process_log_file(
                args.file,
                args.level,
                args.limit
            )
            print(f"\nTotal records displayed: {count}")

    except (FileNotFoundError, PermissionError) as error:
        parser.exit(1, f"Error: {error}\n")
