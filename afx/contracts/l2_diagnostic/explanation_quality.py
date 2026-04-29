"""Explanation quality score contract."""

from pydantic import BaseModel


class ExplanationQualityScore(BaseModel):
    """Quality score for a dynamic explanation."""

    output_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    quality_score: float
    audit_passed: bool
    stage_id: str = "S05"

    class Config:
        frozen = True
