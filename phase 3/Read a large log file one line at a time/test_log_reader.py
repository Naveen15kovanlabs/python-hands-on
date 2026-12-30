import unittest
import tempfile
from pathlib import Path

from log_reader import read_log_lines, filter_log_lines, analyze_log_file


class TestLogReader(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.log_file = Path(self.temp_dir.name) / "test.log"

        self.log_file.write_text(
            "2026-12-30 | INFO | Application started\n"
            "2026-12-30 | WARNING | High memory usage\n"
            "2026-12-30 | ERROR | Database failed\n"
            "2026-12-30 | INFO | Request completed\n"
            "2026-12-30 | DEBUG | Health check\n",
            encoding="utf-8"
        )

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_generator_returns_iterator(self):
        records = read_log_lines(self.log_file)
        self.assertTrue(iter(records) is records)

    def test_read_one_line(self):
        records = read_log_lines(self.log_file)
        first = next(records)

        self.assertEqual(first[0], 1)
        self.assertIn("Application started", first[1])

    def test_filter_error_logs(self):
        errors = list(filter_log_lines(self.log_file, "ERROR"))
        self.assertEqual(len(errors), 1)

    def test_case_insensitive_filter(self):
        warnings = list(filter_log_lines(self.log_file, "warning"))
        self.assertEqual(len(warnings), 1)

    def test_log_statistics(self):
        stats = analyze_log_file(self.log_file)

        self.assertEqual(stats["total_lines"], 5)
        self.assertEqual(stats["info"], 2)
        self.assertEqual(stats["warning"], 1)
        self.assertEqual(stats["error"], 1)
        self.assertEqual(stats["debug"], 1)

    def test_missing_file(self):
        with self.assertRaises(FileNotFoundError):
            list(read_log_lines("missing.log"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
