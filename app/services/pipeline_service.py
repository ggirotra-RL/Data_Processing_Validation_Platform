"""Orchestrates the ETL stages into preview and run workflows."""

from app.models.records import PipelineRunSummary, ProcessedRecord
from app.pipelines.extract import extract_records
from app.pipelines.load import load_records
from app.pipelines.transform import transform_records
from app.pipelines.validate import validate_records
from app.utils.settings import Settings, get_settings


async def preview_pipeline(settings: Settings | None = None) -> list[ProcessedRecord]:
    """Extract and transform records so callers can inspect the result safely."""
    runtime_settings = settings or get_settings()
    extracted = await extract_records(runtime_settings)
    return transform_records(extracted)


async def run_pipeline(settings: Settings | None = None) -> PipelineRunSummary:
    """Execute extract, transform, validate, and load in the normal order."""
    runtime_settings = settings or get_settings()

    extracted = await extract_records(runtime_settings)
    transformed = transform_records(extracted)
    validation_report = validate_records(
        transformed,
        max_error_count=runtime_settings.validation_max_error_count,
    )
    loaded_count = load_records(validation_report.valid_records, runtime_settings)

    return PipelineRunSummary(
        extracted_count=len(extracted),
        transformed_count=len(transformed),
        loaded_count=loaded_count,
        issues=validation_report.issues,
    )
