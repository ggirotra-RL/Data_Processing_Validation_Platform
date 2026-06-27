"""Persist validated records to the configured storage backend."""

import json
from pathlib import Path

from app.models.records import ProcessedRecord
from app.utils.settings import Settings


def load_records(records: list[ProcessedRecord], settings: Settings) -> int:
    """Load processed records into the configured storage backend.

    Local mode serializes the records to JSON on disk. Mongo mode inserts the
    same JSON-ready payload into the ``processed_records`` collection.
    """
    if settings.storage_mode == "mongo":
        return _load_to_mongo(records, settings)
    return _load_to_local_file(records, settings.local_output_path)


def _load_to_local_file(records: list[ProcessedRecord], output_path: Path) -> int:
    """Write the processed records to a JSON file and return the item count."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    serialized = [record.model_dump(mode="json") for record in records]
    output_path.write_text(json.dumps(serialized, indent=2), encoding="utf-8")
    return len(records)


def _load_to_mongo(records: list[ProcessedRecord], settings: Settings) -> int:
    """Insert the processed records into MongoDB and return the item count."""
    if not settings.mongo_uri:
        raise ValueError("DATA_PLATFORM_MONGO_URI must be set when storage_mode is 'mongo'.")

    from pymongo import MongoClient

    client = MongoClient(settings.mongo_uri)
    collection = client[settings.mongo_db]["processed_records"]

    payload = [record.model_dump(mode="json") for record in records]
    if payload:
        collection.insert_many(payload)
    return len(payload)
