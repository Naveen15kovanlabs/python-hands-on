def display_products(data):

    products = data.get("products", [])

    print("\n" + "=" * 55)
    print("                 PRODUCT RECORDS")
    print("=" * 55)

    if not products:
        print("No products found.")
        return

    for product in products:

        print(f"\nProduct ID : {product.get('id')}")
        print(f"Title      : {product.get('title')}")
        print(f"Price      : ${product.get('price')}")
        print(f"Category   : {product.get('category')}")

        print("-" * 55)

    print(f"\nTotal products displayed: {len(products)}")


def display_response(data, operation):

    print("\n" + "=" * 55)
    print(f"             {operation} RESPONSE")
    print("=" * 55)

    if not data:
        print("Operation completed. No response body.")
        return

    if isinstance(data, dict):

        for key, value in data.items():

            print(f"{key}: {value}")

    else:
        print(data)

    print("\nOperation completed successfully.")


def display_error(message):

    print("\n" + "=" * 55)
    print("                  API ERROR")
    print("=" * 55)
    print(message)
    print("=" * 55)
