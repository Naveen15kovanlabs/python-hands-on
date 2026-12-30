import requests
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime

WEBSITES = [
    "https://google.com",
    "https://github.com",
    "https://amazon.com",
    "https://stackoverflow.com",
    "https://www.python.org",
    "https://www.wikipedia.org",
    "https://invalid-website-example.com"
]

TIMEOUT = 5
MAX_WORKERS = 5


def check_website(url):
    start_time = time.perf_counter()

    try:
        response = requests.get(url, timeout=TIMEOUT)
        response_time = round(time.perf_counter() - start_time, 2)

        return {
            "url": url,
            "status": "UP" if response.ok else "DOWN",
            "status_code": response.status_code,
            "response_time": response_time,
            "error": None
        }

    except requests.exceptions.Timeout:
        return {
            "url": url,
            "status": "DOWN",
            "status_code": "N/A",
            "response_time": TIMEOUT,
            "error": "Request timed out"
        }

    except requests.exceptions.RequestException as error:
        return {
            "url": url,
            "status": "DOWN",
            "status_code": "N/A",
            "response_time": round(time.perf_counter() - start_time, 2),
            "error": str(error)
        }


def monitor_websites():
    print("\nWEBSITE AVAILABILITY MONITOR")
    print("=" * 75)
    print(f"Started At: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    overall_start = time.perf_counter()
    results = []

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        futures = {
            executor.submit(check_website, url): url
            for url in WEBSITES
        }

        for future in as_completed(futures):
            result = future.result()
            results.append(result)

            print(
                f"{result['url']:<35} "
                f"{result['status']:<6} "
                f"{str(result['status_code']):<8} "
                f"{result['response_time']}s"
            )

            if result["error"]:
                print(f"  Error: {result['error']}")

    total_time = round(time.perf_counter() - overall_start, 2)

    available = sum(result["status"] == "UP" for result in results)
    unavailable = len(results) - available

    print("\n" + "=" * 75)
    print("MONITORING SUMMARY")
    print("=" * 75)
    print(f"Total Websites : {len(WEBSITES)}")
    print(f"Available      : {available}")
    print(f"Unavailable    : {unavailable}")
    print(f"Execution Time : {total_time} seconds")
    print("=" * 75)


if __name__ == "__main__":
    monitor_websites()
