# PeopleDesk — Employee Management System

PeopleDesk is a Python desktop app for maintaining an employee directory. The CustomTkinter interface lets you manage records and see how employees are distributed across departments. Records persist between launches in [employees.json](employees.json).

[![PeopleDesk screenshot 893](screenshots/Screenshot%20%28893%29.png)](https://github.com/Naveen15kovanlabs/python-hands-on/blob/74083ed5b6f610136b2bf44c99576f04177117f6/console%20app%20to%20manage%20employee%20records/screenshots/Screenshot%20%28893%29.png)

[![PeopleDesk screenshot 894](screenshots/Screenshot%20%28894%29.png)](https://github.com/Naveen15kovanlabs/python-hands-on/blob/74083ed5b6f610136b2bf44c99576f04177117f6/console%20app%20to%20manage%20employee%20records/screenshots/Screenshot%20%28894%29.png)

[![PeopleDesk screenshot 895](screenshots/Screenshot%20%28895%29.png)](https://github.com/Naveen15kovanlabs/python-hands-on/blob/74083ed5b6f610136b2bf44c99576f04177117f6/console%20app%20to%20manage%20employee%20records/screenshots/Screenshot%20%28895%29.png)

## Run in PowerShell

Open a PowerShell terminal at the root of the `python-hands-on` project. For the first launch, run the following commands.

```powershell
Set-Location '.\console app to manage employee records'
python -m pip install -r requirements.txt
python main.py
```

Python 3.10 or later with Tkinter is recommended. For subsequent launches, run `python main.py` from the app folder.

## Features

- The dashboard shows employee and department totals and counts employees whose joining date falls in the current month.
- **Recent additions** lists the last five records added. Click a name to open the employee’s profile.
- Add, edit, and delete employees through the employee form and table.
- Search by employee ID or name and filter by department.
- Select a table row to edit or delete it. Double-click a row to edit it.
- Scroll horizontally to see all nine employee fields.
- Click any table heading to sort, use Details for a read-only employee record, and use Reset to clear filters.
- The dashboard includes a department breakdown with record counts and percentages.
- Press `Ctrl+N` to open the add form, `Ctrl+F` to focus search, `Ctrl+Enter` to save a form, or `Esc` to close it.

## Architecture

| File | Responsibility |
| --- | --- |
| `main.py` | CustomTkinter interface and event handlers |
| `employee_service.py` | CRUD, search, filtering, uniqueness, dashboard statistics |
| `validators.py` | Required fields and input validation using Python and regular expressions |
| `storage.py` | JSON loading and atomic file replacement |
| `employees.json` | Persistent employee records |
| `requirements.txt` | CustomTkinter and Pillow dependencies |
| `assets/` | Directory reserved for application assets |

## Validation and storage

All nine fields are required. Employee IDs are unique regardless of capitalisation. Age must be a whole number between 18 and 100, salary must be a finite positive number, mobile numbers must contain ten digits, and joining dates must use `YYYY-MM-DD`. The email field checks a basic email address format.

The application creates an empty JSON file on first use if it is missing. If the file is unreadable, malformed, or contains invalid employee records, the application displays an error and preserves the existing file. Restore or repair the file after making a backup, then reopen the application. Writes use a temporary file and atomic replacement to protect the previous data if saving fails.

Use one running instance of the application when editing employee data.

If you edit `employees.json` manually, keep the records in a JSON array and store mobile numbers as strings. Save the file and reopen the Employees page to load the changes.
