import time
import unittest

from execution_timer import timer, execution_stats


@timer(log_result=True)
def process_data(count, delay=0.1):
    time.sleep(delay)
    return sum(range(count))


@timer()
def divide(a, b):
    time.sleep(0.05)
    return a / b


class TestExecutionTimer(unittest.TestCase):

    def setUp(self):
        divide.total_calls = 0
        divide.failed_calls = 0
        divide.total_time = 0.0

        process_data.total_calls = 0
        process_data.failed_calls = 0
        process_data.total_time = 0.0

    def test_function_result(self):
        self.assertEqual(process_data(10, 0.01), 45)

    def test_function_arguments(self):
        self.assertEqual(divide(20, 4), 5)

    def test_exception_handling(self):
        with self.assertRaises(ZeroDivisionError):
            divide(10, 0)

        self.assertEqual(divide.failed_calls, 1)

    def test_execution_statistics(self):
        divide(20, 4)
        divide(30, 5)

        stats = execution_stats(divide)

        self.assertEqual(stats["total_calls"], 2)
        self.assertEqual(stats["successful_calls"], 2)
        self.assertEqual(stats["failed_calls"], 0)

    def test_function_metadata(self):
        self.assertEqual(process_data.__name__, "process_data")

    def test_statistics_structure(self):
        stats = execution_stats(process_data)

        self.assertIn("average_time", stats)
        self.assertIn("total_time", stats)


if __name__ == "__main__":
    unittest.main(verbosity=2)
