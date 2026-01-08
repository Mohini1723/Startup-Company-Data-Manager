# Startup Company Data Manager

A FastAPI application to manage startup company data, generate it using AI, and persist it to an SQLite database.

## Docker Setup

### Prerequisites
- [Docker](https://docs.docker.com/get-docker/) installed
- [Docker Compose](https://docs.docker.com/compose/install/) installed

### Environment Setup

1. Copy the example environment file:
   ```bash
   cp .env.example .env
   ```
2. Open `.env` and configure your API keys:
   - `ANTHROPIC_API_KEY`: Your Anthropic API key (optional).
   - `GEMINI_API_KEY`: Your Google Gemini API key (required for data generation).
   - **Database Config**: `DATABASE_URL`, `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_DB` are pre-filled for the containerized Postgres service.

### Build and Run

Run the following commands to get the application up and running:

```bash
# Build containers
docker compose build

# Start Backend + Database
docker compose up -d

# Run Data Generator (One-off task)
docker compose run --rm data_generator

# View logs
docker compose logs -f

# Stop services
docker compose down
```

### Accessing the Application

- **API Documentation**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **API Root**: [http://localhost:8000](http://localhost:8000)

### Data Generation

The data generation script runs inside the containerized environment or locally.
To run it locally (if you have python installed):
```bash
python generate_data.py
```
To run it inside the docker container (if you want to ensure the environment is consistent):
```bash
docker compose exec backend python generate_data.py
```
*Note: Ensure you have populated `startup_data.json` if you want to load data.*

### Troubleshooting

- **Port Conflict**: If port 8000 is already in use, you can change the port in `.env` or run:
  ```bash
  API_PORT=8001 docker compose up
  ```
- **Database Persistence**: Data is stored in `startup_data.db` which is mounted from your local directory. Ensure you don't delete this file if you want to keep your data.
