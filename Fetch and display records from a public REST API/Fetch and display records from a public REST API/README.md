# Fetch and Display Records from a Public REST API

## Project Overview

A Python utility that connects to a public REST API,
fetches records using HTTP GET requests, processes JSON
responses and displays the retrieved information.

## Public API

JSONPlaceholder

https://jsonplaceholder.typicode.com/

## API Resources

- Users
- Posts
- Todos

## Technologies Used

- Python
- Requests library
- HTTP
- REST API
- JSON

## Project Structure

```text
Fetch and display records from a public REST API/
|
|-- main.py
|-- api_client.py
|-- display.py
|-- requirements.txt
|-- README.md
|-- learnings.md
|-- .gitignore
```

## Installation

Install the required dependency:

```powershell
python -m pip install -r requirements.txt
```

## Run the Application

```powershell
python main.py
```

## Features

- Fetch records from a public REST API.
- Support users, posts and todos endpoints.
- Send HTTP GET requests.
- Process JSON responses.
- Validate HTTP status codes.
- Handle connection errors and timeouts.
- Display records in a readable format.

## API Endpoints

| Resource | Endpoint |
|---|---|
| Users | /users |
| Posts | /posts |
| Todos | /todos |

## API Base URL

https://jsonplaceholder.typicode.com
