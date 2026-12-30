# Python Iterators and Generators - Log File Streaming

## Objective
Read and process large log files one line at a time without
loading the entire file into memory.

## Features
- Generator-based file streaming using yield.
- Lazy evaluation.
- Iterator protocol.
- Log severity filtering.
- Streaming statistics using Counter.
- Command-line interface using argparse.
- Exception handling.
- Unit testing using unittest.

## Files
- log_reader.py: Log streaming and analysis.
- generate_logs.py: Sample log generator.
- test_log_reader.py: Unit tests.
- sample_app.log: Generated log data.
- requirements.txt: Dependencies.

## Generate Sample Logs
python generate_logs.py

## Run Tests
python -m unittest -v test_log_reader.py

## Read First 20 Lines
python log_reader.py sample_app.log --limit 20

## Filter Errors
python log_reader.py sample_app.log --level ERROR --limit 20

## Statistics
python log_reader.py sample_app.log --stats

## Dependencies
Python standard library only.
