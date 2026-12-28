# Learnings - API Records to SQLite Synchronization

## 1. API Integration

I learned how to connect a Python application to an external REST API
using the requests library.

I used HTTP GET requests to retrieve JSON records from DummyJSON.

I also implemented pagination to fetch records in multiple batches
instead of depending on a single API response.

## 2. JSON Processing

I learned how API responses are converted into Python dictionaries
and lists.

I extracted the required fields and converted them into a normalized
structure before storing them in the database.

## 3. SQLite Database

I learned how to create and manage SQLite databases using Python.

I implemented tables with primary keys, unique constraints and indexes.

I also learned how to use parameterized SQL queries instead of
directly building SQL statements with string concatenation.

## 4. Duplicate Prevention

I used the API record ID as the primary key and email as a unique field.

Before inserting a record, the synchronization engine checks whether
the record already exists.

This prevents repeated API executions from creating duplicate rows.

## 5. Change Detection

I implemented SHA-256 hashing to identify whether an API record
has changed.

If the hash remains the same, the record is skipped.

If the hash changes, the existing database record is updated.

## 6. Data Validation

I implemented validation for required fields, IDs and email addresses.

Invalid records are rejected before database insertion.

## 7. Logging and Error Handling

I used Python logging to track the synchronization process.

API failures, database errors and record processing activities
are written to a log file.

I also implemented retry handling for API requests.

## 8. Synchronization Reports

I generated JSON reports containing insertion, update,
unchanged and rejected record counts.

The reports also include database statistics and department summaries.

## 9. Idempotent Execution

I understood the concept of idempotency.

The same synchronization process can be executed repeatedly
without creating duplicate records when the source data is unchanged.

## 10. Overall Learning

This task helped me understand how API integration, data validation,
database operations and automation work together.

I also gained practical experience in building a modular Python
application instead of putting the complete implementation
inside a single script.
