# Function Execution Time Decorator

## Objective
Build a reusable Python decorator to monitor function execution time.

## Features
- Generic positional and keyword argument support.
- Configurable decorator using a decorator factory.
- Accurate timing with time.perf_counter().
- Function metadata preservation using functools.wraps.
- Exception handling and propagation.
- SUCCESS and FAILED execution status.
- Optional result logging.
- Total, successful and failed call statistics.
- Average execution time calculation.
- Unit testing using unittest.

## Files
- execution_timer.py: Decorator and statistics implementation.
- test_execution_timer.py: Unit tests.
- requirements.txt: Dependency information.
- logs/execution.log: Runtime execution logs.

## Run Tests

```powershell
python -m unittest -v test_execution_timer.py
```

## Dependencies
Python standard library only.
