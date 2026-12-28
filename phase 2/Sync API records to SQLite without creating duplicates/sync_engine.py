import logging
import sqlite3

from validators import validate_records


class SyncEngine:

    def __init__(self, database):
        self.database = database

    def synchronize(self, api_records):

        valid_records, invalid_count = validate_records(
            api_records
        )

        stats = {
            "fetched": len(api_records),
            "valid": len(valid_records),
            "inserted": 0,
            "updated": 0,
            "unchanged": 0,
            "rejected": invalid_count
        }

        logging.info(
            "Validation completed: %s valid, %s invalid",
            len(valid_records),
            invalid_count
        )

        try:

            for record in valid_records:

                existing = self.database.get_record(
                    record["remote_id"]
                )

                if existing is None:

                    try:

                        self.database.insert_record(record)

                        stats["inserted"] += 1

                        logging.info(
                            "Inserted new record: %s",
                            record["remote_id"]
                        )

                    except sqlite3.IntegrityError as error:

                        stats["rejected"] += 1

                        logging.warning(
                            "Insert rejected for ID %s: %s",
                            record["remote_id"],
                            error
                        )

                elif (
                    existing["payload_hash"]
                    == record["payload_hash"]
                ):

                    stats["unchanged"] += 1

                else:

                    try:

                        self.database.update_record(record)

                        stats["updated"] += 1

                        logging.info(
                            "Updated record: %s",
                            record["remote_id"]
                        )

                    except sqlite3.IntegrityError as error:

                        stats["rejected"] += 1

                        logging.warning(
                            "Update rejected for ID %s: %s",
                            record["remote_id"],
                            error
                        )

            self.database.commit()

        except Exception:

            self.database.rollback()

            logging.exception(
                "Database synchronization failed"
            )

            raise

        logging.info("Synchronization processing completed")

        return stats
