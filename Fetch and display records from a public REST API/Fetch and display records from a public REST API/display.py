def display_records(records, resource):

    if not records:
        print("\nNo records available.")
        return

    print("\n" + "=" * 65)
    print(f"             {resource.upper()} RECORDS")
    print("=" * 65)

    for record in records:

        print(f"\nRecord ID: {record.get('id', 'N/A')}")

        if resource == "users":

            address = record.get("address", {})

            print(f"Name     : {record.get('name', 'N/A')}")
            print(f"Username : {record.get('username', 'N/A')}")
            print(f"Email    : {record.get('email', 'N/A')}")
            print(f"City     : {address.get('city', 'N/A')}")

        elif resource == "posts":

            print(f"User ID  : {record.get('userId', 'N/A')}")
            print(f"Title    : {record.get('title', 'N/A')}")
            print(f"Body     : {record.get('body', 'N/A')}")

        elif resource == "todos":

            print(f"User ID  : {record.get('userId', 'N/A')}")
            print(f"Title    : {record.get('title', 'N/A')}")
            print(f"Completed: {record.get('completed', 'N/A')}")

        print("-" * 65)

    print(f"\nTotal records fetched: {len(records)}")
    print("Status: SUCCESS")
