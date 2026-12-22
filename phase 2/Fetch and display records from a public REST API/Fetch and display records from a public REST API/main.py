from api_client import fetch_records, APIClientError
from display import display_records


def main():

    print("\n" + "=" * 65)
    print("             PUBLIC API DATA FETCHER")
    print("=" * 65)

    print("\nSelect the records you want to fetch:")
    print("1. Users")
    print("2. Posts")
    print("3. Todos")

    choices = {
        "1": "users",
        "2": "posts",
        "3": "todos"
    }

    choice = input("\nEnter your choice (1-3): ").strip()

    if choice not in choices:
        print("\nInvalid choice. Please select 1, 2 or 3.")
        return

    resource = choices[choice]

    print(f"\nFetching {resource} records...")

    try:

        records = fetch_records(resource)

        print("\nSuccessfully connected to the public REST API!")

        display_records(records, resource)

    except APIClientError as error:

        print(f"\nAPI ERROR: {error}")
        print("Unable to retrieve records.")

    except KeyboardInterrupt:

        print("\nOperation cancelled by user.")


if __name__ == "__main__":
    main()
