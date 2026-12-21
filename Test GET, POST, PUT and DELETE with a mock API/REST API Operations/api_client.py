import requests

BASE_URL = "https://dummyjson.com"
TIMEOUT = 10


class APIError(Exception):
    """Custom exception for API request failures."""


def send_request(method, endpoint, payload=None):
    """Send an HTTP request and return the JSON response."""

    url = f"{BASE_URL}{endpoint}"

    try:
        print(f"\nSending {method} request...")
        print(f"URL: {url}")

        response = requests.request(
            method=method,
            url=url,
            json=payload,
            timeout=TIMEOUT
        )

        print(f"HTTP Status Code: {response.status_code}")

        response.raise_for_status()

        if not response.content:
            return {}

        return response.json()

    except requests.exceptions.Timeout as error:
        raise APIError("Request timed out.") from error

    except requests.exceptions.ConnectionError as error:
        raise APIError("Unable to connect to the API.") from error

    except requests.exceptions.HTTPError as error:
        raise APIError(
            f"HTTP request failed: {error}"
        ) from error

    except requests.exceptions.RequestException as error:
        raise APIError(
            f"Request failed: {error}"
        ) from error

    except ValueError as error:
        raise APIError(
            "Invalid JSON response received."
        ) from error


def get_request(endpoint):
    return send_request("GET", endpoint)


def post_request(endpoint, payload):
    return send_request("POST", endpoint, payload)


def put_request(endpoint, payload):
    return send_request("PUT", endpoint, payload)


def delete_request(endpoint):
    return send_request("DELETE", endpoint)
