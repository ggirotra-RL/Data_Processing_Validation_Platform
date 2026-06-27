"""Pipeline unit tests that verify the transform and validate stages."""

from app.models.records import ProcessedRecord, SourceRecord
from app.pipelines.transform import transform_records
from app.pipelines.validate import validate_records


def test_transform_records_maps_payload_to_processed_model() -> None:
    """Confirm the transform step normalizes raw payload fields correctly."""
    records = [
        SourceRecord(
            record_id="1",
            source="test",
            payload={"name": "Acme", "amount": "14.5", "category": "invoice"},
        )
    ]

    transformed = transform_records(records)

    assert transformed[0].name == "Acme"
    assert transformed[0].amount == 14.5
    assert transformed[0].category == "invoice"


def test_validate_records_filters_invalid_rows() -> None:
    """Confirm validation keeps good rows and reports the bad ones."""
    records = [
        ProcessedRecord(record_id="1", source="test", name="Valid", amount=10),
        ProcessedRecord(record_id="2", source="test", name="", amount=5),
        ProcessedRecord(record_id="3", source="test", name="Broken", amount=-1),
    ]

    report = validate_records(records)

    assert len(report.valid_records) == 1
    assert len(report.issues) == 2
