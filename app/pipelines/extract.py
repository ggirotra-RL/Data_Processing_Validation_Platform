"""Fetch source data and normalize it into source records."""

from typing import Any

import httpx

from app.models.records import SourceRecord
from app.utils.settings import Settings

_SAMPLE_PAYLOAD = [
    {"id": "1001", "name": "Acme Corp", "amount": 1250.75, "category": "invoice"},
    {"id": "1002", "name": "Northwind", "amount": 980.0, "category": "invoice"},
    {"id": "1003", "customer": "Contoso", "amount": 0, "category": "credit"},
]


async def extract_records(settings: Settings) -> list[SourceRecord]:
    """Return source records from the configured API or built-in sample data.

    The mock source keeps the project runnable without external dependencies,
    while a real HTTP URL is fetched through ``httpx`` and converted into the
    internal ``SourceRecord`` shape used by the rest of the pipeline.
    """
    if settings.source_api_url.startswith("mock://"):
        payload = _SAMPLE_PAYLOAD
    else:
        payload = await _fetch_remote_payload(settings.source_api_url)

    return [
        SourceRecord(
            record_id=str(item.get("id", index)),
            source="external-api",
            payload=item,
        )
        for index, item in enumerate(payload, start=1)
    ]


async def _fetch_remote_payload(source_api_url: str) -> list[dict[str, Any]]:
    """Fetch a JSON payload from a remote HTTP endpoint.

    The response may be either a list of items or a dictionary with an
    ``items`` field. Any other shape is treated as empty input so downstream
    stages can continue without special-case branching.
    """
    async with httpx.AsyncClient(timeout=15) as client:
        response = await client.get(source_api_url)
        response.raise_for_status()

    raw_payload = response.json()
    if isinstance(raw_payload, dict):
        items = raw_payload.get("items", [])
        return items if isinstance(items, list) else []
    if isinstance(raw_payload, list):
        return raw_payload
    return []
