# Customer API

A RESTful Customer Management API built using **FastAPI, PostgreSQL, SQLAlchemy and Alembic**. The project includes API key authentication, CRUD operations, pagination, webhook signature verification and automated integration tests.

## Features

- Create, read, update and delete customers.
- PostgreSQL database integration using SQLAlchemy.
- Database migrations using Alembic.
- API key authentication using the `X-API-Key` header.
- Pagination for customer listing.
- Duplicate email validation.
- Webhook signature verification using HMAC-SHA256.
- Automated integration tests using Pytest.
- Test coverage reporting using pytest-cov.

## Tech Stack

- Python 3.12
- FastAPI
- PostgreSQL
- SQLAlchemy
- Alembic
- Pydantic
- Pytest
- HTTPX

## Project Structure

```text
customer-api/
├── src/
│   ├── routes/
│   │   ├── customers.py
│   │   └── webhooks.py
│   ├── database.py
│   ├── key.py
│   ├── main.py
│   ├── models.py
│   └── schemas.py
├── tests/
│   ├── conftest.py
│   ├── test_customers.py
│   └── test_webhooks.py
├── alembic/
├── .env.example
├── .gitignore
├── alembic.ini
├── pyproject.toml
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/dineshkumarr-jpj/customer-api.git
cd customer-api
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -e .
```

## Environment Variables

Create a `.env` file in the project root.

Configure these variables:

```env
DATABASE_URL=your_postgresql_connection_string
API_KEY=your_api_key
WEBHOOK_SECRET=your_webhook_secret
```

Never commit your actual `.env` file or secrets to GitHub.

## Database Migration

Run Alembic migrations:

```bash
alembic upgrade head
```

## Run the Application

```bash
uvicorn src.main:app --reload
```

Open the API documentation:

http://127.0.0.1:8000/docs

## API Endpoints

All customer endpoints require the `X-API-Key` header.

| Method | Endpoint | Description |
|---|---|---|
| POST | `/customers` | Create customer |
| GET | `/customers` | List customers |
| GET | `/customers/{customer_id}` | Get customer |
| PUT | `/customers/{customer_id}` | Update customer |
| DELETE | `/customers/{customer_id}` | Delete customer |
| GET | `/health` | Health check |
| POST | `/webhooks/customer-events` | Receive customer webhook |

### Pagination

The customer listing endpoint supports pagination.

Example:

```text
GET /customers?page=1&per_page=10
```

### Error Handling

- `401` – Missing or invalid API key / webhook signature.
- `404` – Customer not found.
- `409` – Duplicate customer email.
- `422` – Invalid request data.

## Webhook Security

The webhook endpoint verifies incoming requests using HMAC-SHA256.

It checks the `X-Signature` header against a signature generated from the original request body and the configured webhook secret.

Invalid or missing signatures are rejected.

## Automated Testing

Run all integration tests:

```bash
python -m pytest -v
```

Run tests with coverage:

```bash
python -m pytest --cov=src --cov-report=term-missing
```

### Current Test Results

- Customer integration tests: 8 passed.
- Webhook integration tests: 3 passed.
- Total: 11 passed.
- Current reported code coverage: 90%.

## Future Improvements

- Add more successful CRUD endpoint test cases.
- Improve database connection and error handling.
- Add continuous integration using GitHub Actions.
- Improve test coverage.

## Author

Developed as a Customer API project using FastAPI and PostgreSQL.
