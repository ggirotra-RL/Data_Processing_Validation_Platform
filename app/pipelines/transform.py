"""Convert raw source records into processed records with normalized fields."""

from app.models.records import ProcessedRecord, SourceRecord


def transform_records(records: list[SourceRecord]) -> list[ProcessedRecord]:
    """Map source payloads into the canonical processed record model.

    The transform step pulls out the fields the pipeline cares about, coerces
    the amount into a numeric value, and keeps any remaining payload fields in
    ``metadata`` so nothing is lost.
    """
    transformed: list[ProcessedRecord] = []

    for record in records:
        payload = record.payload
        name = str(payload.get("name") or payload.get("customer") or "").strip()
        amount = _parse_amount(payload.get("amount"))
        category = str(payload.get("category") or "uncategorized").strip()
        metadata = {
            key: value
            for key, value in payload.items()
            if key not in {"id", "name", "customer", "amount", "category"}
        }

        transformed.append(
            ProcessedRecord(
                record_id=record.record_id,
                source=record.source,
                name=name,
                amount=amount,
                category=category,
                metadata=metadata,
            )
        )

    return transformed


def _parse_amount(raw_amount: object) -> float:
    """Convert an incoming amount value to ``float`` or return a sentinel.

    Invalid values are mapped to ``-1.0`` so validation can flag the row later
    instead of failing the transform step outright.
    """
    try:
        return float(raw_amount)
    except (TypeError, ValueError):
        return -1.0
