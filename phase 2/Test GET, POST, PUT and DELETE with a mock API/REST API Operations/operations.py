from api_client import (
    get_request,
    post_request,
    put_request,
    delete_request
)


def get_products():
    """Retrieve products from the API."""

    return get_request("/products?limit=10")


def create_product(title, price):
    """Create a new product using POST."""

    payload = {
        "title": title,
        "price": price
    }

    return post_request("/products/add", payload)


def update_product(product_id, title, price):
    """Update an existing product using PUT."""

    payload = {
        "title": title,
        "price": price
    }

    endpoint = f"/products/{product_id}"

    return put_request(endpoint, payload)


def delete_product(product_id):
    """Delete a product using DELETE."""

    endpoint = f"/products/{product_id}"

    return delete_request(endpoint)
