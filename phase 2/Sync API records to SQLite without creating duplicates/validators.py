import json
import re
import hashlib


def validate_record(record):
    """
    Validate and normalize one API record.
    Returns a normalized dictionary or None.
    """

    if not isinstance(record, dict):
        return None

    required_fields = [
        "id",
        "firstName",
        "lastName",
        "email"
    ]

    for field in required_fields:
        if record.get(field) in (None, ""):
            return None

    try:
        remote_id = int(record["id"])
    except (ValueError, TypeError):
        return None

    if remote_id <= 0:
        return None

    email = str(record["email"]).strip().lower()

    email_pattern = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"

    if not re.match(email_pattern, email):
        return None

    first_name = str(record["firstName"]).strip()
    last_name = str(record["lastName"]).strip()

    if not first_name or not last_name:
        return None

    company = record.get("company") or {}

    normalized = {
        "remote_id": remote_id,
        "email": email,
        "full_name": f"{first_name} {last_name}",
        "department": str(
            company.get("department", "Unknown")
        ).strip(),
        "company_name": str(
            company.get("name", "Unknown")
        ).strip(),
        "phone": str(record.get("phone", "")).strip(),
        "source_payload": json.dumps(
            record,
            sort_keys=True,
            separators=(",", ":")
        )
    }

    normalized["payload_hash"] = hashlib.sha256(
        normalized["source_payload"].encode("utf-8")
    ).hexdigest()

    return normalized


def validate_records(records):
    """
    Validate a complete API response.
    """

    valid_records = []
    invalid_count = 0

    for record in records:
        normalized = validate_record(record)

        if normalized is None:
            invalid_count += 1
        else:
            valid_records.append(normalized)

    return valid_records, invalid_count
