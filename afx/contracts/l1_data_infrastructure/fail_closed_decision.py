"""L1 fail-closed decision contract."""

from pydantic import BaseModel
from typing import Literal


class Layer1FailClosedDecision(BaseModel):
    """Fail-closed decision at L1 boundary."""

    run_id: str
    tenant_id: str
    workspace_id: str
    stage_id: str = "S01"
    decision: Literal["pass", "fail_closed", "review_required"]
    reason: str | None = None
    snapshot_id: str | None = None

    class Config:
        frozen = True
