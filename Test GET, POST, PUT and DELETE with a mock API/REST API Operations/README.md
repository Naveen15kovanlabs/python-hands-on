# REST API Operations

## Project Overview

A Python application that demonstrates the four main HTTP
methods used in REST API communication.

The application uses DummyJSON as a mock REST API to
test GET, POST, PUT and DELETE operations.

## API Used

DummyJSON

https://dummyjson.com/

## Technologies

- Python
- Requests library
- HTTP
- REST API
- JSON
- PowerShell

## HTTP Operations

| Method | Operation |
|---|---|
| GET | Retrieve product records |
| POST | Create a product |
| PUT | Update a product |
| DELETE | Delete a product |

## Project Structure

```text
REST API Operations/
|
|-- main.py
|-- api_client.py
|-- operations.py
|-- display.py
|-- requirements.txt
|-- README.md
|-- learnings.md
|-- .gitignore
```

## Installation

Install the required Python package:

```powershell
python -m pip install -r requirements.txt
```

## Run the Application

```powershell
python main.py
```

## API Endpoints

Base URL:

https://dummyjson.com

GET:
https://dummyjson.com/products

POST:
https://dummyjson.com/products/add

PUT:
https://dummyjson.com/products/1

DELETE:
https://dummyjson.com/products/1

## Features

- Fetch product records.
- Create product records.
- Update existing product records.
- Delete product records.
- Handle JSON request and response data.
- Validate HTTP response status.
- Handle connection and timeout errors.
- Provide an interactive terminal menu.

## Note

DummyJSON simulates POST, PUT and DELETE operations.
These operations do not permanently modify its database.
