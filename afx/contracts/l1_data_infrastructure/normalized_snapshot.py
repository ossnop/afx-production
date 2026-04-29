"""Normalized snapshot contract."""

from pydantic import BaseModel, Field
from typing import Literal


class NormalizedSnapshotContract(BaseModel):
    """Normalized snapshot produced at S02."""

    normalized_snapshot_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    source_snapshot_id: str
    produced_at: str
    normalization_state: Literal["normalized", "partial", "failed"]
    record_count: int
    stage_id: str = "S02"

    class Config:
        frozen = True
