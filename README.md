# Automated Data Processing & Validation Platform

A production-style Python project that demonstrates ETL-style data processing, validation, API exposure, and storage integration patterns.

## What it includes

- FastAPI application entrypoint and API routes
- Extract, transform, validate, and load pipeline modules
- Settings-based configuration for local or MongoDB-backed storage
- Unit and API smoke tests
- Docker and docker-compose setup
- Script entrypoint for running the pipeline outside the API

## Project structure

```text
data-platform/
├── app/
│   ├── main.py
│   ├── api/
│   ├── services/
│   ├── pipelines/
│   ├── models/
│   └── utils/
├── tests/
├── scripts/
├── configs/
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── README.md
```

## How it works

The application is organized as a small ETL flow with a thin API wrapper on
top:

- `app.main.create_app()` builds the FastAPI app, mounts the API router, and
  exposes the root metadata endpoint.
- `app.api.routes` defines the HTTP endpoints used to check health, preview
  the pipeline output, and run the full pipeline.
- `app.services.pipeline_service` coordinates the end-to-end workflow by
  calling extract, transform, validate, and load in order.
- `app.pipelines.extract` fetches source data from either the built-in sample
  payload or a configured HTTP endpoint.
- `app.pipelines.transform` normalizes raw payloads into the processed record
  shape used by the rest of the app.
- `app.pipelines.validate` checks required fields, numeric amounts, and
  duplicate record IDs.
- `app.pipelines.load` writes accepted records to local JSON storage or MongoDB.
- `app.utils.settings` reads runtime configuration from environment variables.
- `app.models.records` defines the record and summary models passed between
  stages.

This means the "preview" endpoint stops after transformation, while the "run"
endpoint executes the full load path and returns a summary of counts plus any
validation issues.

## Quick start

### 1. Create a virtual environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 2. Run the API

```powershell
uvicorn app.main:app --reload
```

### 3. Run the pipeline directly

```powershell
python scripts/run_pipeline.py
```

### 4. Run tests

```powershell
pytest
```

The test suite currently covers two slices of behavior:

- `tests/test_pipeline.py` checks the transform and validate stages directly.
- `tests/test_api.py` smoke-tests the root and health endpoints.

That split mirrors the app structure: unit-level checks for pipeline logic and
light API checks for request handling.

## Configuration

Environment variables use the `DATA_PLATFORM_` prefix.

- `DATA_PLATFORM_SOURCE_API_URL`: Source endpoint for extraction. Defaults to `mock://sample`.
- `DATA_PLATFORM_STORAGE_MODE`: `local` or `mongo`.
- `DATA_PLATFORM_LOCAL_OUTPUT_PATH`: Local JSON output path.
- `DATA_PLATFORM_MONGO_URI`: MongoDB connection string.
- `DATA_PLATFORM_MONGO_DB`: MongoDB database name.

See `configs/app.example.yaml` for a sample runtime configuration.

## API endpoints

- `GET /` basic service info
- `GET /api/health` health status
- `POST /api/pipeline/run` executes the ETL flow
- `GET /api/pipeline/preview` extracts and transforms without loading

## Notes

The default configuration uses a mock source and local JSON output so the scaffold runs without external dependencies. Switching to MongoDB only requires environment variables or docker-compose.
