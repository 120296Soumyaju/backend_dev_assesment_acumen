## Customer Data Pipeline Assessment

This project implements a simple customer data pipeline using three Docker services:

- **Flask mock server** (`mock-server`): serves customer data from a JSON file.
- **FastAPI pipeline service** (`pipeline-service`): ingests data from Flask into PostgreSQL using `dlt` and exposes query APIs.
- **PostgreSQL** (`postgres`): relational database storing customers.

### Project Structure

- `docker-compose.yml`
- `mock-server/`
  - `app.py`
  - `data/customers.json`
  - `Dockerfile`
  - `requirements.txt`
- `pipeline-service/`
  - `main.py`
  - `database.py`
  - `models/customer.py`
  - `services/ingestion.py`
  - `Dockerfile`
  - `requirements.txt`

### Running the Stack

From the project root:

```bash
docker compose up -d --build
```

This starts:

- PostgreSQL on `localhost:5432`
- Flask mock server on `http://localhost:5000`
- FastAPI pipeline service on `http://localhost:8000`

### Endpoints

#### Flask mock server (port 5000)

- **GET** `/api/health` – health check.
- **GET** `/api/customers?page=1&limit=5` – paginated customers.
- **GET** `/api/customers/{id}` – single customer or 404.

Response format for list:

```json
{
  "data": [...],
  "total": 20,
  "page": 1,
  "limit": 10
}
```

#### FastAPI pipeline service (port 8000)

- **GET** `/api/health` – health check.
- **POST** `/api/ingest` – fetches all data from Flask (auto‑pagination) and upserts into PostgreSQL via `dlt`.
  - Returns: `{"status": "success", "records_processed": 20}`
- **GET** `/api/customers?page=1&limit=5` – paginated customers from PostgreSQL.
- **GET** `/api/customers/{id}` – single customer from PostgreSQL or 404.

### Manual Testing

Start all services:

```bash
docker compose up -d --build
```

Test Flask:

```bash
curl.exe "http://localhost:5000/api/customers?page=1&limit=5"
```

Ingest data:

```bash
curl.exe -X POST "http://localhost:8000/api/ingest"
```

Postman:
- `POST` `http://localhost:8000/api/ingest`
- Request body: none / empty

Get customers from PostgreSQL via FastAPI:

```bash
curl.exe "http://localhost:8000/api/customers?page=1&limit=5"
```

Fetch a single customer:

```bash
curl.exe "http://localhost:8000/api/customers/1"
```

