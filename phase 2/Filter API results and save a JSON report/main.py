import json
import logging
import os
import sys
from datetime import datetime, timezone
from pathlib import Path
from logging.handlers import RotatingFileHandler

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

BASE_DIR = Path(__file__).resolve().parent
CONFIG_FILE = BASE_DIR / "config.json"
LOG_DIR = BASE_DIR / "logs"


def setup_logging():
    LOG_DIR.mkdir(parents=True, exist_ok=True)

    logger = logging.getLogger("api_processor")
    logger.setLevel(logging.INFO)

    if logger.handlers:
        return logger

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )

    file_handler = RotatingFileHandler(
        LOG_DIR / "api_processor.log",
        maxBytes=1_000_000,
        backupCount=5,
        encoding="utf-8"
    )
    file_handler.setFormatter(formatter)

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger


logger = setup_logging()


def load_config():
    with CONFIG_FILE.open("r", encoding="utf-8-sig") as file:
        config = json.load(file)

    for section in ["api", "filters", "report"]:
        if section not in config:
            raise ValueError(f"Missing configuration section: {section}")

    return config


def create_session(max_retries):
    retry_strategy = Retry(
        total=max_retries,
        backoff_factor=1,
        status_forcelist=[429, 500, 502, 503, 504],
        allowed_methods=["GET"],
        respect_retry_after_header=True
    )

    adapter = HTTPAdapter(max_retries=retry_strategy)
    session = requests.Session()

    session.mount("https://", adapter)
    session.mount("http://", adapter)

    session.headers.update({
        "Accept": "application/json",
        "User-Agent": "Python-API-Response-Processor/1.0"
    })

    return session


def fetch_api_data(url, timeout, session):
    logger.info("Connecting to API: %s", url)

    response = session.get(url, timeout=timeout)
    response.raise_for_status()

    data = response.json()

    if not isinstance(data, list):
        raise ValueError("Expected a JSON list from API")

    logger.info("Retrieved %d records", len(data))
    return data


def validate_records(records):
    valid_records = []
    invalid_count = 0

    for record in records:
        if not isinstance(record, dict):
            invalid_count += 1
            continue

        address = record.get("address")

        if not isinstance(address, dict):
            invalid_count += 1
            continue

        required_fields = ["id", "name", "email"]

        if not all(record.get(field) for field in required_fields):
            invalid_count += 1
            continue

        if not isinstance(address.get("city"), str):
            invalid_count += 1
            continue

        valid_records.append(record)

    logger.info(
        "Validation: %d valid, %d invalid",
        len(valid_records),
        invalid_count
    )

    return valid_records, invalid_count


def filter_records(records, filters):
    city_filter = filters.get("city", "").strip().casefold()
    filtered_records = []

    for record in records:
        city = record["address"]["city"]

        if city_filter and city.casefold() != city_filter:
            continue

        filtered_records.append({
            "id": record["id"],
            "name": record["name"],
            "email": record["email"],
            "city": city,
            "company": record.get("company", {}).get(
                "name", "Unknown"
            )
        })

    logger.info(
        "Filtering completed: %d matching records",
        len(filtered_records)
    )

    return filtered_records


def generate_report(
    total_received,
    total_valid,
    invalid_count,
    filtered_records,
    filters
):
    return {
        "report_metadata": {
            "report_name": "API Response Processing Report",
            "generated_at_utc": datetime.now(
                timezone.utc
            ).isoformat(),
            "source": "JSONPlaceholder API"
        },
        "processing_summary": {
            "total_records_received": total_received,
            "valid_records": total_valid,
            "invalid_records": invalid_count,
            "filtered_records": len(filtered_records)
        },
        "applied_filters": filters,
        "results": filtered_records
    }


def save_report(report, output_directory, filename):
    output_path = BASE_DIR / output_directory
    output_path.mkdir(parents=True, exist_ok=True)

    report_path = output_path / filename
    temporary_path = report_path.with_suffix(
        report_path.suffix + ".tmp"
    )

    try:
        with temporary_path.open("w", encoding="utf-8") as file:
            json.dump(
                report,
                file,
                indent=4,
                ensure_ascii=False
            )

        os.replace(temporary_path, report_path)

        logger.info("JSON report saved: %s", report_path)
        return report_path

    except OSError:
        temporary_path.unlink(missing_ok=True)
        raise


def main():
    logger.info("API Response Processing started")

    try:
        config = load_config()
        api_config = config["api"]
        report_config = config["report"]

        with create_session(
            api_config["max_retries"]
        ) as session:
            records = fetch_api_data(
                api_config["url"],
                api_config["timeout"],
                session
            )

        valid_records, invalid_count = validate_records(records)

        filtered_records = filter_records(
            valid_records,
            config["filters"]
        )

        report = generate_report(
            len(records),
            len(valid_records),
            invalid_count,
            filtered_records,
            config["filters"]
        )

        report_path = save_report(
            report,
            report_config["output_directory"],
            report_config["filename"]
        )

        logger.info("Processing completed successfully")
        logger.info("Report location: %s", report_path)

    except Exception as error:
        logger.exception("API processing failed: %s", error)
        sys.exit(1)


if __name__ == "__main__":
    main()
