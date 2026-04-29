"""Explanation evaluation record contract."""

from pydantic import BaseModel


class ExplanationEvaluationRecord(BaseModel):
    """Record of explanation evaluation."""

    evaluation_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    explanation_id: str
    score: float
    passed: bool
    stage_id: str = "S08"

    class Config:
        frozen = True
