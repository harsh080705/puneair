# PuneAir

An automated data pipeline and live dashboard that collects hourly air quality and weather data for Pune, cleans and stores it in PostgreSQL, and surfaces trends, area comparisons, and pollution alerts.

## Architecture

```mermaid
flowchart LR
    API["Public APIs<br/>(Open-Meteo, OpenAQ)"] --> Ingest["Python Ingestion Job<br/>(ingestion/)"]
    Cron["GitHub Actions Cron"] -.-> Ingest
    Ingest --> DB[("PostgreSQL")]
    DB --> Backend["Spring Boot REST API<br/>(JWT Auth + Swagger)"]
    Backend --> Frontend["React Dashboard<br/>(Tailwind + Recharts)"]
```

## Tech Stack

- **Data Pipeline:** Python (`requests`, `pandas`, `psycopg2`/`SQLAlchemy`, `pytest`)
- **Database:** PostgreSQL (Docker for local dev)
- **Backend:** Java 17+, Spring Boot (Web, JPA, Validation, Spring Security + JWT, OpenAPI/Swagger)
- **Frontend:** React, Vite, Tailwind CSS, Recharts
- **CI/CD & Automation:** Docker Compose, GitHub Actions (`ci.yml`, `ingest.yml`)

## Project Structure

```text
puneair/
├── ingestion/          # Python: fetch, clean, load
│   ├── fetchers/       # one file per data source
│   ├── cleaning.py
│   ├── load.py
│   └── tests/
├── backend/            # Spring Boot (Java 17+)
│   └── src/main/java/...  (controller, service, repository, dto, config)
├── frontend/           # React + Tailwind + Recharts
├── docker-compose.yml
├── .github/workflows/  # ci.yml, ingest.yml (cron)
└── README.md
```

## Quick Start (Day 1)

1. Start PostgreSQL in Docker:
   ```bash
   docker compose up -d postgres
   ```
2. Run the Open-Meteo fetcher for Pune:
   ```bash
   pip install -r ingestion/requirements.txt
   python ingestion/fetchers/open_meteo.py
   ```

## Screenshots

_Coming in Week 3._

## Live Links

- **Frontend Dashboard:** _Coming in Week 4_
- **Backend API / Swagger UI:** _Coming in Week 4_
