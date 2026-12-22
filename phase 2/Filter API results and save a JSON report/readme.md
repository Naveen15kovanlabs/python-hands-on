# API Response Processing

## Overview

A Python automation project that fetches data from a REST API, validates and filters the response, and generates a structured JSON report.

## Objective

- Fetch records from an external API.
- Validate the API response.
- Filter records based on configured conditions.
- Generate and save a JSON report.
- Maintain execution logs and handle API errors.

## Technologies Used

- Python
- Requests
- REST API
- JSON
- Logging
- PowerShell

## Project Structure

```text
Filter API results and save a JSON report/
│
├── main.py
├── config.json
├── requirements.txt
│
├── output/
│   └── api_report.json
│
└── logs/
    └── api_processor.log
```

## Implementation

1. Connected to the JSONPlaceholder API using HTTP GET requests.
2. Configured request timeouts and automatic retries.
3. Validated the received API records.
4. Filtered users based on their city.
5. Generated a JSON report containing processing statistics and filtered results.
6. Implemented logging and exception handling.

## Configuration

The `config.json` file controls:

- API URL
- Request timeout
- Retry count
- City filter
- Report filename and output directory

## Execution

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

Run the application:

```powershell
python main.py
```

View the generated report:

```powershell
Get-Content output\api_report.json
```

## Output

The generated JSON report contains:

- Report metadata
- Total records received
- Valid and invalid record counts
- Number of filtered records
- Applied filter conditions
- Filtered user details

## Learnings

- Working with REST APIs using Python.
- Processing JSON responses.
- Filtering data using Python dictionaries and lists.
- Implementing logging and exception handling.
- Generating structured JSON reports.
- Managing API request timeouts and retries.

## Pros

- Modular and reusable code.
- Configurable filtering.
- Automatic retry handling.
- Structured reporting and logging.

## Cons

- Uses a demo API rather than a production data source.
- Current filtering supports city-based matching only.
- API authentication and pagination are not implemented.

**Status:** Completed