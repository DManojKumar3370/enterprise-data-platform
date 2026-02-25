# Enterprise Data Platform (Mini Project)

This project is a small end-to-end **enterprise-style data platform** running locally with Docker. It includes a source database, a warehouse, object storage, an orchestration layer, and a FastAPI-based data API.

## Stack Overview

- **Postgres (source_db)** – simulates an operational source system seeded with sample data.
- **Postgres (warehouse_db)** – stores transformed, analytics-ready tables.
- **MinIO** – S3-compatible object storage for raw files (e.g. customer reviews CSV).
- **Apache Airflow** – orchestrates the data pipeline from source to warehouse.
- **dbt** – for SQL-based transformations and modeling.
- **Great Expectations** – for data quality checks.
- **FastAPI data API** – exposes analytics and raw data via HTTP with JWT-based RBAC.

All services are defined and run via `docker-compose`.

## Project Structure

```text
.
├── .env                    # Local environment variables (not committed)
├── .env.example            # Example env vars for setup
├── docker-compose.yml      # Orchestration for all services
├── backup.sh               # Backup script
├── airflow/
│   └── dags/
│       └── data_platform_pipeline.py   # Main Airflow DAG
├── data_api/
│   ├── Dockerfile
│   └── main.py             # FastAPI app (health + RBAC endpoints)
├── dbt_project/            # dbt project (models, config)
├── great_expectations/     # Data quality checks
├── backups/                # Database and object store backups
├── seeds/
│   ├── source_db/
│   │   └── init.sql        # Seeds for source_db
│   └── minio_files/
│       └── customer_reviews.csv   # Raw reviews data for MinIO
└── tests/                  # Automated tests
```

## Prerequisites

- Docker and Docker Compose installed
- Python 3.10+ (optional, for generating JWTs locally)
- Git

## Environment Configuration

Copy the example env file:

```bash
cp .env.example .env
```

Adjust values in `.env` as needed:

```text
SOURCE_DB_NAME=source_db
SOURCE_DB_USER=source_user
SOURCE_DB_PASSWORD=source_password

WAREHOUSE_DB_NAME=warehouse_db
WAREHOUSE_DB_USER=warehouse_user
WAREHOUSE_DB_PASSWORD=warehouse_password

MINIO_ROOT_USER=minioadmin
MINIO_ROOT_PASSWORD=minioadmin

AIRFLOW__CORE__FERNET_KEY=CHANGE_ME
AIRFLOW__CORE__EXECUTOR=SequentialExecutor
AIRFLOW__CORE__LOAD_EXAMPLES=False

DATA_API_JWT_SECRET=CHANGE_ME_SECRET
DATA_API_PORT=8000

FMP_API_KEY=YOUR_FMP_KEY_HERE
```

## Running the Platform

From the project root:

```bash
docker-compose up -d --build
```

Key URLs once containers are running:

- Airflow UI: http://localhost:8080
- Data API: http://localhost:8000
- MinIO Console: http://localhost:9000

Check container statuses:

```bash
docker-compose ps
```

## Airflow Pipeline

The main DAG (`data_platform_pipeline.py`) is responsible for:

- Loading and seeding data into source_db
- Transforming data into warehouse_db
- Integrating with MinIO and dbt for advanced workflows

To trigger:

1. Open Airflow at http://localhost:8080
2. Enable and trigger the data_platform_pipeline DAG
3. Monitor task runs via the UI

## Data API

### Health Check

```bash
GET /health
```

Example:

```bash
curl http://localhost:8000/health
```

Response:

```json
{"status": "ok"}
```

### Authentication and RBAC

The API uses JWT tokens with role claims. Roles are: `analyst` and `admin`.

Generate tokens in Python:

```python
from jose import jwt

secret = "CHANGE_ME_SECRET"
algorithm = "HS256"

token_analyst = jwt.encode({"role": "analyst"}, secret, algorithm=algorithm)
token_admin = jwt.encode({"role": "admin"}, secret, algorithm=algorithm)

print("analyst:", token_analyst)
print("admin:", token_admin)
```

### Endpoints

**Daily Sales (Analytics)**

```bash
GET /api/v1/sales/daily
Authorization: Bearer <TOKEN>
```

Allowed roles: analyst, admin

**Raw Reviews (Restricted)**

```bash
GET /api/v1/reviews/raw
Authorization: Bearer <TOKEN>
```

Allowed roles: admin only

## Development Notes

- **dbt**: Use the `dbt_project` folder for warehouse modeling and transformations.
- **Great Expectations**: Integrate data quality checks into the Airflow DAG.
- **Tests**: Add automated tests (pytest) for pipelines and API.
- **Backups**: Use `backups` folder and `backup.sh` for backup procedures.

## Version Control

A `.gitignore` file prevents committing sensitive files (.env, logs, backups). Commit history follows small, meaningful steps for easy tracking.

This setup provides a realistic, lightweight example of an enterprise data platform running entirely on your local machine using Docker.
