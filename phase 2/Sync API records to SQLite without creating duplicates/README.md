# API Records to SQLite Synchronization

## Overview

This project implements an automated API-to-SQLite data synchronization
workflow using Python.

It fetches user records from DummyJSON, validates incoming data,
stores records in SQLite and prevents duplicate entries across
repeated executions.

## Architecture

API
 |
 v
API Client
 |
 v
Response Validation
 |
 v
Synchronization Engine
 |
 v
SQLite Database
 |
 v
JSON Report and Application Logs

## Technology Stack

- Python
- Requests
- SQLite
- SQL
- JSON
- Logging

## Project Structure

- main.py: Application entry point
- api_client.py: API communication and pagination
- database.py: SQLite database operations
- sync_engine.py: Insert, update and duplicate detection
- validators.py: Input validation and payload hashing
- reports.py: JSON report generation
- config.json: Application configuration
- data/: SQLite database storage
- logs/: Execution logs
- output/: Synchronization reports

## API Source

https://dummyjson.com/users

The API client uses pagination and fetches all available records.
The configured page size is 100.

## Installation

Create and activate a virtual environment:

    python -m venv .venv

    .venv\Scripts\Activate.ps1

Install dependencies:

    pip install -r requirements.txt

## Execution

    python main.py

## Synchronization Logic

Each API record is identified using its remote ID.

The SQLite table uses:

- remote_id as the primary key
- email as a unique field
- SHA-256 payload hash for change detection

The synchronization engine performs:

1. Insert records that do not exist.
2. Skip records whose payload has not changed.
3. Update records whose payload has changed.
4. Reject invalid records and uniqueness conflicts.

## Idempotency

Running the program repeatedly with unchanged API data
does not create duplicate records.

## Generated Outputs

- data/api_records.db
- logs/sync.log
- output/sync_report_*.json

## Database Inspection

The database contains api_records and sync_history tables.

Use SQLite tools or Python to inspect the stored records.

## Error Handling

The application handles:

- API request failures
- Request timeouts
- Invalid JSON responses
- Invalid input records
- Database uniqueness conflicts
- Database transaction failures

## Limitations

This project synchronizes records returned by the API.
It does not automatically delete local records that disappear
from the API.

The source API is a demonstration service, not a production
employee-management API.
