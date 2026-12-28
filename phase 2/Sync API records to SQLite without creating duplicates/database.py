import sqlite3
import logging
from pathlib import Path
from datetime import datetime, timezone


class Database:

    def __init__(self, database_path):
        self.database_path = Path(database_path)

        self.database_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        self.connection = sqlite3.connect(
            str(self.database_path),
            timeout=30
        )

        self.connection.row_factory = sqlite3.Row

        self.connection.execute(
            "PRAGMA journal_mode=WAL"
        )

        self.connection.execute(
            "PRAGMA foreign_keys=ON"
        )

        self.create_tables()

    def create_tables(self):
        """
        Create the main synchronization table
        and synchronization history table.
        """

        self.connection.executescript("""
            CREATE TABLE IF NOT EXISTS api_records (

                remote_id INTEGER PRIMARY KEY,

                email TEXT NOT NULL UNIQUE,

                full_name TEXT NOT NULL,

                department TEXT,

                company_name TEXT,

                phone TEXT,

                payload_hash TEXT NOT NULL,

                source_payload TEXT NOT NULL,

                created_at TEXT NOT NULL,

                updated_at TEXT NOT NULL
            );

            CREATE INDEX IF NOT EXISTS
            idx_api_records_department
            ON api_records(department);

            CREATE INDEX IF NOT EXISTS
            idx_api_records_email
            ON api_records(email);

            CREATE TABLE IF NOT EXISTS sync_history (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                started_at TEXT NOT NULL,

                completed_at TEXT,

                fetched INTEGER DEFAULT 0,

                inserted INTEGER DEFAULT 0,

                updated INTEGER DEFAULT 0,

                unchanged INTEGER DEFAULT 0,

                rejected INTEGER DEFAULT 0,

                status TEXT
            );
        """)

        self.connection.commit()

        logging.info("Database tables initialized")

    def get_record(self, remote_id):

        return self.connection.execute(
            """
            SELECT *
            FROM api_records
            WHERE remote_id = ?
            """,
            (remote_id,)
        ).fetchone()

    def insert_record(self, record):

        now = datetime.now(timezone.utc).isoformat()

        self.connection.execute(
            """
            INSERT INTO api_records (
                remote_id,
                email,
                full_name,
                department,
                company_name,
                phone,
                payload_hash,
                source_payload,
                created_at,
                updated_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                record["remote_id"],
                record["email"],
                record["full_name"],
                record["department"],
                record["company_name"],
                record["phone"],
                record["payload_hash"],
                record["source_payload"],
                now,
                now
            )
        )

    def update_record(self, record):

        now = datetime.now(timezone.utc).isoformat()

        self.connection.execute(
            """
            UPDATE api_records
            SET
                email = ?,
                full_name = ?,
                department = ?,
                company_name = ?,
                phone = ?,
                payload_hash = ?,
                source_payload = ?,
                updated_at = ?
            WHERE remote_id = ?
            """,
            (
                record["email"],
                record["full_name"],
                record["department"],
                record["company_name"],
                record["phone"],
                record["payload_hash"],
                record["source_payload"],
                now,
                record["remote_id"]
            )
        )

    def start_sync(self):

        cursor = self.connection.execute(
            """
            INSERT INTO sync_history (
                started_at,
                status
            )
            VALUES (?, ?)
            """,
            (
                datetime.now(timezone.utc).isoformat(),
                "RUNNING"
            )
        )

        self.connection.commit()

        return cursor.lastrowid

    def finish_sync(self, sync_id, stats, status):

        self.connection.execute(
            """
            UPDATE sync_history
            SET
                completed_at = ?,
                fetched = ?,
                inserted = ?,
                updated = ?,
                unchanged = ?,
                rejected = ?,
                status = ?
            WHERE id = ?
            """,
            (
                datetime.now(timezone.utc).isoformat(),
                stats["fetched"],
                stats["inserted"],
                stats["updated"],
                stats["unchanged"],
                stats["rejected"],
                status,
                sync_id
            )
        )

        self.connection.commit()

    def get_statistics(self):

        return self.connection.execute(
            """
            SELECT
                COUNT(*) AS total_records,
                COUNT(DISTINCT email) AS unique_emails
            FROM api_records
            """
        ).fetchone()

    def get_department_summary(self):

        return self.connection.execute(
            """
            SELECT
                department,
                COUNT(*) AS employee_count
            FROM api_records
            GROUP BY department
            ORDER BY employee_count DESC
            """
        ).fetchall()

    def get_recent_records(self, limit=10):

        return self.connection.execute(
            """
            SELECT
                remote_id,
                full_name,
                email,
                department,
                updated_at
            FROM api_records
            ORDER BY remote_id
            LIMIT ?
            """,
            (limit,)
        ).fetchall()

    def commit(self):
        self.connection.commit()

    def rollback(self):
        self.connection.rollback()

    def close(self):
        self.connection.close()
