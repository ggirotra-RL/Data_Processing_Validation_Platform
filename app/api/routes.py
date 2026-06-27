"""HTTP routes that expose pipeline health and execution endpoints."""

from fastapi import APIRouter, Depends

from app.models.records import PipelineRunSummary, ProcessedRecord
from app.services.pipeline_service import preview_pipeline, run_pipeline
from app.utils.settings import Settings, get_settings

router = APIRouter()


@router.get("/health", tags=["health"])
async def health_check() -> dict[str, str]:
    """Report that the API layer is reachable."""
    return {"status": "healthy"}


@router.post("/pipeline/run", response_model=PipelineRunSummary, tags=["pipeline"])
async def run_pipeline_route(
    settings: Settings = Depends(get_settings),
) -> PipelineRunSummary:
    """Run the full ETL pipeline and return a run summary."""
    return await run_pipeline(settings)


@router.get("/pipeline/preview", response_model=list[ProcessedRecord], tags=["pipeline"])
async def preview_pipeline_route(
    settings: Settings = Depends(get_settings),
) -> list[ProcessedRecord]:
    """Preview the pipeline output without writing any loaded records."""
    return await preview_pipeline(settings)
