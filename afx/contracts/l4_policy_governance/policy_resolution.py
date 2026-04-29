"""Policy resolution contract."""

from pydantic import BaseModel
from typing import Literal


class PolicyResolution(BaseModel):
    """Policy resolution at S08."""

    policy_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    resolution: Literal["approved", "rejected", "needs_review", "blocked"]
    reason: str | None = None
    stage_id: str = "S08"

    class Config:
        frozen = True
