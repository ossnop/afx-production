"""Classified signature contract."""

from pydantic import BaseModel, Field
from typing import Literal


class ClassifiedSignature(BaseModel):
    """Classified signature candidate at S05."""

    pattern_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    signature_type: Literal["metric", "behavioral", "seasonal", "anomaly", "attribution", "multi_touch"]
    confidence: float
    lane_id: str | None = None
    stage_id: str = "S05"

    class Config:
        frozen = True
