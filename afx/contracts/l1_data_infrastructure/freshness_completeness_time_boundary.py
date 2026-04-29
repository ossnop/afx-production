"""Freshness, completeness, and time boundary contract."""

from pydantic import BaseModel, Field


class FreshnessCompletenessTimeBoundary(BaseModel):
    """Freshness and completeness boundary for a data snapshot."""

    source_snapshot_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    freshness_seconds: int | None = None
    completeness_pct: float | None = None
    time_boundary_start: str | None = None
    time_boundary_end: str | None = None
    stage_id: str = "S02"

    class Config:
        frozen = True
