# Log Filtering CLI

A Python command-line application for filtering application logs using argparse.

## Features
- Filter by log severity
- Search using keywords
- Filter by date
- Combine multiple filters
- Export matching logs
- Input validation and exception handling

## Requirements
- Python 3.10+
- No external dependencies

## Usage
```powershell
python main.py --file logs/app.log
python main.py --file logs/app.log --level ERROR
python main.py --file logs/app.log --search database
python main.py --file logs/app.log --date 2026-12-30
python main.py --file logs/app.log --level ERROR --output output/errors.log
python main.py --help
```

## Project Structure
- main.py - CLI application
- logs/app.log - Sample application logs
- output/ - Filtered log reports
- requirements.txt - Dependencies
