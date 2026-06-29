# AGENTS.md

## Cursor Cloud specific instructions

This is a Python 3.12 FastAPI ETL service ("Automated Data Processing & Validation
Platform"). It is backend-only; there is no separate frontend. The interactive
Swagger UI at `/docs` serves as the human-facing surface.

### Environment
- Dependencies live in a virtualenv at `.venv` (created by the startup update
  script from `requirements.txt`). Activate it with `. .venv/bin/activate` before
  running any command, or invoke binaries directly via `.venv/bin/<tool>`.

### Run / test / lint (single service)
- Tests: `python -m pytest` (default mock source + local JSON storage, no external
  services needed). See `tests/`.
- Dev server: `uvicorn app.main:app --reload --host 0.0.0.0 --port 8000`, then the
  endpoints documented in `README.md` (`/`, `/api/health`, `/api/pipeline/run`,
  `/api/pipeline/preview`) and Swagger at `/docs`.
- Lint: no linter/formatter is configured in this repo (no ruff/flake8/pyproject
  config). There is no lint command to run.

### Non-obvious gotchas
- `python scripts/run_pipeline.py` (as written in `README.md`) fails with
  `ModuleNotFoundError: No module named 'app'` because the repo root is not on
  `sys.path`. Run it as `PYTHONPATH=. python scripts/run_pipeline.py` (or
  `python -m scripts.run_pipeline`) from the repo root.
- Default config (`DATA_PLATFORM_STORAGE_MODE=local`) writes output to
  `data/output/records.json`; no MongoDB is required. MongoDB mode is optional and
  only needed when running via `docker-compose.yml` or with the `DATA_PLATFORM_*`
  Mongo env vars set.
