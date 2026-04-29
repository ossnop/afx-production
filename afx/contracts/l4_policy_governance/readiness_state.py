"""Readiness state record contract."""

from pydantic import BaseModel
from typing import Literal


class ReadinessStateRecord(BaseModel):
    """Readiness state record at S08."""

    artifact_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    readiness: Literal["not_ready", "review_required", "internal_only", "member_safe", "review_safe", "public_safe", "locked"]
    blockers: list[str] = []
    stage_id: str = "S08"

    class Config:
        frozen = True
