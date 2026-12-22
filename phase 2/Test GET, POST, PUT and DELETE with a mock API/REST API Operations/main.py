from api_client import APIError
from operations import (
    get_products,
    create_product,
    update_product,
    delete_product
)
from display import (
    display_products,
    display_response,
    display_error
)


def main():

    while True:

        print("\n" + "=" * 55)
        print("              REST API OPERATIONS")
        print("=" * 55)

        print("\n1. GET    - Fetch products")
        print("2. POST   - Create a product")
        print("3. PUT    - Update a product")
        print("4. DELETE - Delete a product")
        print("5. EXIT")

        choice = input("\nEnter your choice (1-5): ").strip()

        if choice == "5":
            print("\nExiting REST API Operations.")
            break

        try:

            if choice == "1":

                data = get_products()

                display_products(data)

                display_response(
                    {"total": data.get("total")},
                    "GET"
                )

            elif choice == "2":

                title = input("Enter product title: ").strip()

                if not title:
                    print("Product title cannot be empty.")
                    continue

                price = float(input("Enter product price: "))

                if price < 0:
                    print("Price cannot be negative.")
                    continue

                data = create_product(title, price)

                display_response(data, "POST")

            elif choice == "3":

                product_id = int(
                    input("Enter product ID to update: ")
                )

                if product_id <= 0:
                    print("Product ID must be positive.")
                    continue

                title = input("Enter new product title: ").strip()

                if not title:
                    print("Product title cannot be empty.")
                    continue

                price = float(input("Enter new price: "))

                if price < 0:
                    print("Price cannot be negative.")
                    continue

                data = update_product(
                    product_id,
                    title,
                    price
                )

                display_response(data, "PUT")

            elif choice == "4":

                product_id = int(
                    input("Enter product ID to delete: ")
                )

                if product_id <= 0:
                    print("Product ID must be positive.")
                    continue

                data = delete_product(product_id)

                display_response(data, "DELETE")

            else:

                print("\nInvalid choice. Select 1 to 5.")

        except APIError as error:

            display_error(str(error))

        except ValueError:

            print("\nInvalid input. Please enter a valid number.")

        except KeyboardInterrupt:

            print("\nOperation cancelled by user.")
            break


if __name__ == "__main__":
    main()
