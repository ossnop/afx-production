"""Source snapshot contract."""

from pydantic import BaseModel, Field
from typing import Literal


class SourceSnapshotContract(BaseModel):
    """Snapshot produced at S01 intake."""

    source_snapshot_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    connector_id: str
    extracted_at: str
    snapshot_state: Literal[
        "captured",
        "captured_with_warning",
        "partial",
        "failed",
        "blocked",
    ]
    record_count: int | None = None
    error_detail: str | None = None

    class Config:
        frozen = True
