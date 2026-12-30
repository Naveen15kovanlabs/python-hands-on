from config import AppConfig


def main():
    try:
        config = AppConfig()
        config.validate()

        print("Configuration loaded successfully.")
        config.display()

    except ValueError as error:
        print(f"Configuration Error: {error}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
