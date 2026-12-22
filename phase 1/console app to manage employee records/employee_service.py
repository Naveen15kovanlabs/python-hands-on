"""Employee operations independent of the desktop interface."""

from storage import EmployeeStorage, StorageError
from validators import ValidationError, validate_employee


class EmployeeService:
    def __init__(self, storage=None):
        self.storage = storage or EmployeeStorage()

    def list_employees(self, query='', department=None):
        records = self.storage.load()
        seen = set()
        for record in records:
            try:
                validate_employee(record)
                employee_id = record['employee_id'].strip().casefold()
                if employee_id in seen:
                    raise ValueError('Duplicate employee IDs')
                seen.add(employee_id)
                if not all(isinstance(record[key], str) for key in ('employee_id', 'name', 'department', 'designation', 'email', 'mobile', 'joining_date')):
                    raise ValueError('Invalid field type')
            except (ValueError, KeyError, AttributeError, TypeError) as exc:
                raise StorageError(f'Invalid employee record: {exc}. Existing data has been preserved.') from exc
        query = query.strip().casefold()
        return [record for record in records
                if (not department or record['department'].casefold() == department.casefold())
                and (query in record['employee_id'].casefold() or query in record['name'].casefold())]

    def add_employee(self, data):
        employee = validate_employee(data)
        records = self.list_employees()
        self._check_unique(records, employee['employee_id'])
        records.append(employee)
        self.storage.save(records)
        return employee

    def update_employee(self, original_id, data):
        employee = validate_employee(data)
        records = self.list_employees()
        index = self._find_index(records, original_id)
        self._check_unique(records, employee['employee_id'], index)
        records[index] = employee
        self.storage.save(records)
        return employee

    def delete_employee(self, employee_id):
        records = self.list_employees()
        records.pop(self._find_index(records, employee_id))
        self.storage.save(records)

    def dashboard(self):
        records = self.list_employees()
        departments = sorted({record['department'].casefold() for record in records})
        return {'total': len(records), 'departments': len(departments), 'recent': list(reversed(records[-5:]))}

    @staticmethod
    def _find_index(records, employee_id):
        for index, record in enumerate(records):
            if record['employee_id'].casefold() == employee_id.casefold():
                return index
        raise ValidationError('Employee could not be found.')

    @staticmethod
    def _check_unique(records, employee_id, exclude_index=None):
        if any(index != exclude_index and record['employee_id'].casefold() == employee_id.casefold()
               for index, record in enumerate(records)):
            raise ValidationError('Employee ID already exists.')
