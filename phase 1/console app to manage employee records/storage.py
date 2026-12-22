"""JSON persistence with atomic writes and explicit error reporting."""

import json
import os
import tempfile
from pathlib import Path


class StorageError(Exception):
    pass


class EmployeeStorage:
    def __init__(self, path=None):
        self.path = Path(path) if path is not None else Path(__file__).with_name('employees.json')

    def load(self):
        try:
            with self.path.open(encoding='utf-8') as file:
                records = json.load(file)
        except FileNotFoundError:
            self.save([])
            return []
        except (OSError, ValueError) as exc:
            raise StorageError(f'Cannot read {self.path.name}: {exc}. Existing data has been preserved.') from exc
        if not isinstance(records, list) or any(not isinstance(item, dict) for item in records):
            raise StorageError('Employee data must be a JSON list of objects. Existing data has been preserved.')
        return records

    def save(self, records):
        temporary_path = None
        try:
            with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', dir=self.path.parent,
                                             delete=False, suffix='.tmp') as file:
                temporary_path = Path(file.name)
                json.dump(records, file, ensure_ascii=False, indent=2, allow_nan=False)
                file.write('\n')
                file.flush()
                os.fsync(file.fileno())
            os.replace(temporary_path, self.path)
        except (OSError, ValueError, TypeError) as exc:
            raise StorageError(f'Could not save employee data: {exc}') from exc
        finally:
            if temporary_path is not None and temporary_path.exists():
                try:
                    temporary_path.unlink()
                except OSError:
                    pass
