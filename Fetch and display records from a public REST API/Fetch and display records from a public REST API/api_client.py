import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


class APIClientError(Exception):
    """Custom exception for API client errors."""


def fetch_records(resource):
    """Fetch records from the JSONPlaceholder public REST API."""

    allowed_resources = ("users", "posts", "todos")

    if resource not in allowed_resources:
        raise APIClientError("Unsupported API resource.")

    url = f"{BASE_URL}/{resource}"

    try:
        print(f"\nSending HTTP GET request: {url}")

        response = requests.get(url, timeout=10)

        print(f"HTTP Status Code: {response.status_code}")

        response.raise_for_status()

        records = response.json()

        if not isinstance(records, list):
            raise APIClientError("Unexpected API response format.")

        return records

    except requests.exceptions.Timeout as error:
        raise APIClientError("Request timed out.") from error

    except requests.exceptions.ConnectionError as error:
        raise APIClientError("Unable to connect to the API.") from error

    except requests.exceptions.HTTPError as error:
        raise APIClientError(
            f"HTTP request failed: {error}"
        ) from error

    except requests.exceptions.RequestException as error:
        raise APIClientError(
            f"Request error: {error}"
        ) from error

    except ValueError as error:
        raise APIClientError(
            "The API returned invalid JSON."
        ) from error
