"""Fail-closed decision contract."""

from pydantic import BaseModel
from typing import Literal


class FailClosedDecision(BaseModel):
    """Fail-closed decision at S08."""

    run_id: str
    tenant_id: str
    workspace_id: str
    decision: Literal["pass", "fail_closed", "review_required", "blocked"]
    reason: str | None = None
    artifact_id: str | None = None
    stage_id: str = "S08"

    class Config:
        frozen = True
