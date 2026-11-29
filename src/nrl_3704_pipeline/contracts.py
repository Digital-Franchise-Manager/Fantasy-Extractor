from dataclasses import dataclass, field
from datetime import datetime
from typing import Any


class AuthExpiredError(RuntimeError):
    """Raised when the API responds with 401, 403, or custom 555 (need authorization)."""


class ResourceArchivedError(RuntimeError):
    """Raised when an endpoint returns 404 (off-season or missing route)."""


@dataclass(frozen=True)
class RawDocument:
    source: str
    doc_type: str
    entity_id: str
    fetched_at: datetime
    status_code: int
    payload: dict[str, Any]
    meta: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class ParsedRecord:
    record_type: str
    league_id: str
    raw_data: dict[str, Any]
    source_doc_type: str


@dataclass(frozen=True)
class NormalizedRecord:
    record_type: str
    league_id: str
    data: dict[str, Any]
