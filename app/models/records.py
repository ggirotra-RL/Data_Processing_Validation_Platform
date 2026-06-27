"""Pydantic models that define the pipeline's source, processed, and summary data."""

from datetime import datetime, timezone
from typing import Any

from pydantic import BaseModel, Field


class SourceRecord(BaseModel):
    """Raw record shape emitted by the extraction stage."""
    record_id: str
    source: str
    payload: dict[str, Any]
    received_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class ProcessedRecord(BaseModel):
    """Normalized record shape produced by the transform stage."""
    record_id: str
    source: str
    name: str
    amount: float
    category: str = "uncategorized"
    metadata: dict[str, Any] = Field(default_factory=dict)
    processed_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class ValidationIssue(BaseModel):
    """A single validation problem tied to a field on a processed record."""
    record_id: str
    field: str
    message: str


class ValidationReport(BaseModel):
    """Validation output containing accepted records and the issues found."""
    valid_records: list[ProcessedRecord] = Field(default_factory=list)
    issues: list[ValidationIssue] = Field(default_factory=list)


class PipelineRunSummary(BaseModel):
    """Aggregate counts and validation issues returned by a pipeline run."""
    extracted_count: int
    transformed_count: int
    loaded_count: int
    issues: list[ValidationIssue] = Field(default_factory=list)
