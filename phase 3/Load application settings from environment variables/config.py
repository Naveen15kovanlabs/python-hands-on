import os


class AppConfig:
    def __init__(self):
        self.app_name = os.getenv("APP_NAME", "Python Config App")
        self.app_env = os.getenv("APP_ENV", "development")
        self.app_port = self._get_port()
        self.debug = self._get_boolean("DEBUG", True)
        self.database_url = os.getenv("DATABASE_URL", "sqlite:///app.db")
        self.secret_key = os.getenv("SECRET_KEY")

    @staticmethod
    def _get_port():
        value = os.getenv("APP_PORT", "8000")

        try:
            port = int(value)
            if not 1 <= port <= 65535:
                raise ValueError
            return port
        except ValueError:
            raise ValueError("APP_PORT must be between 1 and 65535.")

    @staticmethod
    def _get_boolean(name, default):
        value = os.getenv(name)

        if value is None:
            return default

        normalized = value.strip().lower()

        if normalized in ("true", "1", "yes"):
            return True

        if normalized in ("false", "0", "no"):
            return False

        raise ValueError(f"{name} must be true or false.")

    def validate(self):
        if not self.app_name.strip():
            raise ValueError("APP_NAME cannot be empty.")

        if not self.database_url.strip():
            raise ValueError("DATABASE_URL cannot be empty.")

    def display(self):
        print("\nApplication Configuration")
        print("-" * 40)
        print(f"Application Name : {self.app_name}")
        print(f"Environment     : {self.app_env}")
        print(f"Application Port: {self.app_port}")
        print(f"Debug Mode      : {self.debug}")
        print(f"Database URL    : {self.database_url}")
        print(f"Secret Key      : {'Configured' if self.secret_key else 'Not configured'}")
        print("-" * 40)
