import json
import logging

from pathlib import Path
from datetime import datetime, timezone


class ReportGenerator:

    def __init__(self, output_directory):
        self.output_directory = Path(output_directory)

        self.output_directory.mkdir(
            parents=True,
            exist_ok=True
        )

    def generate(self, stats, database):

        timestamp = datetime.now(timezone.utc)

        filename = (
            "sync_report_"
            + timestamp.strftime("%Y%m%d_%H%M%S_%f")
            + ".json"
        )

        database_stats = database.get_statistics()

        department_summary = [
            dict(row)
            for row in database.get_department_summary()
        ]

        recent_records = [
            dict(row)
            for row in database.get_recent_records()
        ]

        report = {
            "generated_at": timestamp.isoformat(),
            "status": "SUCCESS",
            "synchronization": stats,
            "database": {
                "total_records": database_stats["total_records"],
                "unique_emails": database_stats["unique_emails"]
            },
            "department_summary": department_summary,
            "recent_records": recent_records
        }

        report_path = self.output_directory / filename

        with open(
            report_path,
            "w",
            encoding="utf-8"
        ) as report_file:

            json.dump(
                report,
                report_file,
                indent=4,
                ensure_ascii=False
            )

        logging.info(
            "Report generated: %s",
            report_path
        )

        return report_path
