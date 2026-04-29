"""Claim posture contract."""

from pydantic import BaseModel
from typing import Literal


class ClaimPosture(BaseModel):
    """Claim posture at S08."""

    artifact_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    posture: Literal["none", "informational", "advisory", "actionable", "critical"]
    justification: str | None = None
    stage_id: str = "S08"

    class Config:
        frozen = True
