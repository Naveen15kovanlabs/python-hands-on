from contextlib import contextmanager
from pathlib import Path


class ManagedFile:
    """Custom context manager for file handling."""

    def __init__(self, file_path, mode="r", encoding="utf-8"):
        self.file_path = Path(file_path)
        self.mode = mode
        self.encoding = encoding
        self.file = None

    def __enter__(self):
        self.file = self.file_path.open(
            self.mode,
            encoding=self.encoding
        )
        return self.file

    def __exit__(self, exc_type, exc_value, traceback):
        if self.file and not self.file.closed:
            self.file.close()

        # False means exceptions are not suppressed.
        return False


@contextmanager
def managed_file(file_path, mode="r", encoding="utf-8"):
    """Generator-based context manager for file handling."""

    with open(file_path, mode, encoding=encoding) as file:
        yield file


def write_file(file_path, content):
    with ManagedFile(file_path, "w") as file:
        file.write(content)


def read_file(file_path):
    with managed_file(file_path, "r") as file:
        return file.read()
