"""Readiness state and exposure level contracts."""

from pydantic import BaseModel, Field
from typing import Literal


class ReadinessState(BaseModel):
    """Readiness state for a given stage or artifact."""

    artifact_id: str
    readiness: Literal[
        "not_ready",
        "review_required",
        "internal_only",
        "member_safe",
        "review_safe",
        "public_safe",
        "locked",
    ]
    stage_id: str
    tenant_id: str
    workspace_id: str

    class Config:
        frozen = True


class ExposureLevel(BaseModel):
    """Exposure level for an output artifact."""

    artifact_id: str
    exposure: Literal["private", "tenant", "member", "review", "public"]
    stage_id: str

    class Config:
        frozen = True
