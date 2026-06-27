"""Standalone script entrypoint for running the full ETL pipeline."""

import asyncio
import json

from app.services.pipeline_service import run_pipeline


if __name__ == "__main__":
    """Run the pipeline and print the JSON summary to stdout."""
    summary = asyncio.run(run_pipeline())
    print(json.dumps(summary.model_dump(mode="json"), indent=2))
