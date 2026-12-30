# Load Application Settings from Environment Variables

## Objective
Load and validate application configuration using environment variables.

## Project Structure
- main.py: Application entry point.
- config.py: Configuration loading and validation.
- .env.example: Example environment configuration.
- .gitignore: Excludes local secrets and Python cache files.

## Run the Application
python main.py

## Configure Environment Variables
Set APP_NAME, APP_ENV, APP_PORT, DEBUG, DATABASE_URL and SECRET_KEY in your environment.

## PowerShell Example
```powershell
$env:APP_NAME = "My Python Application"
$env:APP_ENV = "production"
$env:APP_PORT = "9000"
$env:DEBUG = "false"
$env:DATABASE_URL = "sqlite:///production.db"
$env:SECRET_KEY = "your-local-secret"
python main.py
```

## Concepts
- os.getenv() and environment variables.
- Default configuration values.
- Type conversion and validation.
- Separating configuration from application logic.
- Avoiding hardcoded secrets.
