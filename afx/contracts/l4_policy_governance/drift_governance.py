"""Drift governance contract."""

from pydantic import BaseModel
from typing import Literal


class DriftEvent(BaseModel):
    """Drift event detected at S08."""

    event_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    artifact_id: str
    drift_type: str
    severity: str
    stage_id: str = "S08"


class DriftGovernanceDecision(BaseModel):
    """Drift governance decision."""

    decision_id: str
    event_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    action: Literal["no_action", "watch", "demote", "suspend", "block"]
    reason: str
    stage_id: str = "S08"

    class Config:
        frozen = True
