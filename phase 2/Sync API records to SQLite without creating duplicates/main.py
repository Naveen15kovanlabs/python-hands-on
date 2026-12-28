import json
import logging
import sys
import time

from pathlib import Path

from api_client import APIClient
from database import Database
from sync_engine import SyncEngine
from reports import ReportGenerator


BASE_DIR = Path(__file__).resolve().parent


def load_config():

    config_path = BASE_DIR / "config.json"

    with open(
        config_path,
        "r",
        encoding="utf-8"
    ) as config_file:

        return json.load(config_file)


def setup_logging(config):

    log_path = BASE_DIR / config["logging"]["path"]

    log_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    logging.basicConfig(
        level=getattr(
            logging,
            config["logging"]["level"].upper(),
            logging.INFO
        ),
        format=(
            "%(asctime)s | %(levelname)s | %(message)s"
        ),
        handlers=[
            logging.FileHandler(
                log_path,
                encoding="utf-8"
            ),
            logging.StreamHandler(sys.stdout)
        ],
        force=True
    )


def run():

    start_time = time.perf_counter()

    database = None
    client = None
    sync_id = None

    print("\n" + "=" * 58)
    print("       API TO SQLITE DATA SYNCHRONIZATION")
    print("=" * 58)

    try:

        config = load_config()

        setup_logging(config)

        logging.info("Synchronization process started")

        print("\n[1/5] Initializing SQLite database...")

        database = Database(
            BASE_DIR / config["database"]["path"]
        )

        sync_id = database.start_sync()

        print("      Database initialized successfully")

        print("\n[2/5] Connecting to API...")

        client = APIClient(config["api"])

        print("      API client initialized")

        print("\n[3/5] Fetching API records...")

        api_records = client.fetch_all_records()

        print(
            f"      Records fetched: {len(api_records)}"
        )

        print("\n[4/5] Synchronizing SQLite database...")

        engine = SyncEngine(database)

        stats = engine.synchronize(api_records)

        print(
            f"      New records inserted: {stats['inserted']}"
        )

        print(
            f"      Existing records updated: {stats['updated']}"
        )

        print(
            f"      Unchanged records skipped: {stats['unchanged']}"
        )

        print(
            f"      Invalid/rejected records: {stats['rejected']}"
        )

        print("\n[5/5] Generating synchronization report...")

        generator = ReportGenerator(
            BASE_DIR / config["reporting"]["directory"]
        )

        report_path = generator.generate(
            stats,
            database
        )

        database.finish_sync(
            sync_id,
            stats,
            "SUCCESS"
        )

        duration = round(
            time.perf_counter() - start_time,
            2
        )

        logging.info(
            "Synchronization completed in %s seconds",
            duration
        )

        print(f"      Report: {report_path.relative_to(BASE_DIR)}")

        print("\n" + "=" * 58)
        print("                SYNC COMPLETED")
        print("=" * 58)

        print(
            f"Total fetched: {stats['fetched']}"
        )

        print(
            f"Total inserted: {stats['inserted']}"
        )

        print(
            f"Total updated: {stats['updated']}"
        )

        print(
            f"Total unchanged: {stats['unchanged']}"
        )

        print(
            f"Total rejected: {stats['rejected']}"
        )

        print(
            f"Execution time: {duration} seconds"
        )

        print("=" * 58 + "\n")

    except Exception as error:

        logging.exception(
            "Synchronization process failed: %s",
            error
        )

        if database is not None and sync_id is not None:

            database.finish_sync(
                sync_id,
                {
                    "fetched": 0,
                    "inserted": 0,
                    "updated": 0,
                    "unchanged": 0,
                    "rejected": 0
                },
                "FAILED"
            )

        print(
            f"\nSynchronization failed: {error}"
        )

        raise

    finally:

        if client is not None:
            client.close()

        if database is not None:
            database.close()


if __name__ == "__main__":
    run()
