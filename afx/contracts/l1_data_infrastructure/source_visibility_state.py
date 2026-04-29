"""Source visibility state contract."""

from pydantic import BaseModel, Field
from typing import Literal


class Layer1SourceVisibilityState(BaseModel):
    """Source visibility state at L1."""

    source_snapshot_id: str
    visibility: Literal["full", "partial", "redacted", "blocked"]
    tenant_id: str
    workspace_id: str
    run_id: str
    stage_id: str = "S01"

    class Config:
        frozen = True
