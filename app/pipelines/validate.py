"""Validate processed records and collect issues for bad rows."""

from app.models.records import ProcessedRecord, ValidationIssue, ValidationReport


def validate_records(
    records: list[ProcessedRecord],
    *,
    max_error_count: int = 50,
) -> ValidationReport:
    """Validate records and stop once the configured issue threshold is reached."""
    valid_records: list[ProcessedRecord] = []
    issues: list[ValidationIssue] = []
    seen_record_ids: set[str] = set()

    for record in records:
        record_issues = _validate_record(record, seen_record_ids)
        issues.extend(record_issues)

        if not record_issues:
            valid_records.append(record)

        if len(issues) >= max_error_count:
            break

    return ValidationReport(valid_records=valid_records, issues=issues)


def _validate_record(
    record: ProcessedRecord,
    seen_record_ids: set[str],
) -> list[ValidationIssue]:
    """Apply record-level validation rules and return any discovered issues."""
    issues: list[ValidationIssue] = []

    if not record.name:
        issues.append(
            ValidationIssue(
                record_id=record.record_id,
                field="name",
                message="Name is required after transformation.",
            )
        )

    if record.amount < 0:
        issues.append(
            ValidationIssue(
                record_id=record.record_id,
                field="amount",
                message="Amount must be numeric and non-negative.",
            )
        )

    if record.record_id in seen_record_ids:
        issues.append(
            ValidationIssue(
                record_id=record.record_id,
                field="record_id",
                message="Duplicate record identifier detected.",
            )
        )
    else:
        seen_record_ids.add(record.record_id)

    return issues
