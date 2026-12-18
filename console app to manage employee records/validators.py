"""Validate and normalize employee form data."""

import math
import re
from datetime import date

FIELDS = {
    'employee_id': 'Employee ID', 'name': 'Full name', 'age': 'Age',
    'department': 'Department', 'designation': 'Designation', 'email': 'Email',
    'mobile': 'Mobile number', 'salary': 'Salary', 'joining_date': 'Joining date',
}


class ValidationError(ValueError):
    pass


def validate_employee(data):
    employee = {key: str(data.get(key, '') if data.get(key) is not None else '').strip() for key in FIELDS}
    for key, label in FIELDS.items():
        if not employee[key]:
            raise ValidationError(f'{label} is required.')
    if not re.fullmatch(r'[^\s@]+@[^\s@.]+(?:\.[^\s@.]+)+', employee['email']):
        raise ValidationError('Enter a valid email address.')
    if not re.fullmatch(r'[0-9]{10}', employee['mobile']):
        raise ValidationError('Mobile number must contain exactly 10 digits.')
    if not re.fullmatch(r'[0-9]{1,3}', employee['age']) or not 18 <= int(employee['age']) <= 100:
        raise ValidationError('Age must be a whole number from 18 to 100.')
    try:
        salary = float(employee['salary'])
    except ValueError as exc:
        raise ValidationError('Salary must be a positive number.') from exc
    if not math.isfinite(salary) or salary <= 0:
        raise ValidationError('Salary must be a positive number.')
    try:
        if not re.fullmatch(r'[0-9]{4}-[0-9]{2}-[0-9]{2}', employee['joining_date']):
            raise ValueError
        date.fromisoformat(employee['joining_date'])
    except ValueError as exc:
        raise ValidationError('Enter a valid joining date in YYYY-MM-DD format.') from exc
    employee['age'] = int(employee['age'])
    employee['salary'] = salary
    return employee
