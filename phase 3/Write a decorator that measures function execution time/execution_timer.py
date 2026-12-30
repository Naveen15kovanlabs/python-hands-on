import time
import logging
from functools import wraps


logging.basicConfig(
    filename="logs/execution.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)


def timer(log_result=False):
    def decorator(func):

        @wraps(func)
        def wrapper(*args, **kwargs):
            start = time.perf_counter()
            status = "SUCCESS"

            try:
                result = func(*args, **kwargs)

                if log_result:
                    logging.info("%s returned: %r", func.__name__, result)

                return result

            except Exception:
                status = "FAILED"
                logging.exception("Function %s failed", func.__name__)
                raise

            finally:
                duration = time.perf_counter() - start

                wrapper.total_calls += 1
                wrapper.total_time += duration

                if status == "FAILED":
                    wrapper.failed_calls += 1

                logging.info(
                    "%s | %s | %.6f seconds",
                    func.__name__, status, duration
                )

                print(
                    f"[{status}] {func.__name__}: "
                    f"{duration:.4f} seconds"
                )

        wrapper.total_calls = 0
        wrapper.failed_calls = 0
        wrapper.total_time = 0.0

        return wrapper

    return decorator


def execution_stats(func):
    total = func.total_calls

    return {
        "function": func.__name__,
        "total_calls": total,
        "successful_calls": total - func.failed_calls,
        "failed_calls": func.failed_calls,
        "total_time": round(func.total_time, 6),
        "average_time": round(
            func.total_time / total if total else 0, 6
        )
    }
