import logging
import time
import requests


class APIClient:

    def __init__(self, config):
        self.base_url = config["base_url"]
        self.page_limit = config["page_limit"]
        self.timeout = config["timeout"]
        self.max_retries = config["max_retries"]

        self.session = requests.Session()

        self.session.headers.update({
            "Accept": "application/json",
            "User-Agent": "Python-SQLite-Sync/1.0"
        })

    def fetch_page(self, skip):
        """
        Fetch one page from the API.
        Retry temporary failures.
        """

        params = {
            "limit": self.page_limit,
            "skip": skip
        }

        for attempt in range(1, self.max_retries + 1):

            try:
                response = self.session.get(
                    self.base_url,
                    params=params,
                    timeout=self.timeout
                )

                response.raise_for_status()

                data = response.json()

                if not isinstance(data, dict):
                    raise ValueError("Invalid API response")

                users = data.get("users")

                if not isinstance(users, list):
                    raise ValueError(
                        "API response does not contain users"
                    )

                return data

            except (
                requests.RequestException,
                ValueError
            ) as error:

                logging.warning(
                    "API request attempt %s failed: %s",
                    attempt,
                    error
                )

                if attempt == self.max_retries:
                    raise

                time.sleep(attempt * 2)

    def fetch_all_records(self):
        """
        Fetch all available records using pagination.
        """

        all_records = []
        skip = 0
        total = None

        logging.info("Starting API pagination")

        while True:

            data = self.fetch_page(skip)

            records = data["users"]

            if total is None:
                total = int(data.get("total", len(records)))

            all_records.extend(records)

            logging.info(
                "Fetched %s records. Total collected: %s/%s",
                len(records),
                len(all_records),
                total
            )

            if not records:
                break

            skip += len(records)

            if skip >= total:
                break

        logging.info(
            "API fetching completed. Total records: %s",
            len(all_records)
        )

        return all_records

    def close(self):
        self.session.close()
