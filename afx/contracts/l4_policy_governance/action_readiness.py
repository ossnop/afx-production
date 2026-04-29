"""Action readiness contract."""

from pydantic import BaseModel
from typing import Literal


class ActionReadinessRecord(BaseModel):
    """Action readiness at S09."""

    action_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    readiness: Literal["ready", "blocked", "needs_human_review", "denied"]
    reason: str | None = None
    stage_id: str = "S09"

    class Config:
        frozen = True
