"""KPI lifecycle state contract."""

from pydantic import BaseModel, Field
from typing import Literal


class KPILifecycleState(BaseModel):
    """KPI lifecycle state at any point in time."""

    kpi_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    state: Literal["candidate", "provisional", "canonical", "deprecated", "rejected", "no_claim"]
    promoted_at: str | None = None
    demoted_at: str | None = None
    reason: str | None = None
    stage_id: str = "S03"

    class Config:
        frozen = True


class PromotionScorecard(BaseModel):
    """Scorecard for KPI promotion decision."""

    kpi_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    maturity_score: float
    stability_score: float
    data_quality_score: float
    overall_score: float
    recommendation: Literal["promote", "hold", "demote", "reject"]
    stage_id: str = "S03"

    class Config:
        frozen = True


class HITLReviewOutput(BaseModel):
    """Human-in-the-loop review output for KPI promotion."""

    review_id: str
    kpi_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    decision: Literal["approved", "rejected", "deferred"]
    reviewer_note: str | None = None
    reviewed_at: str
    stage_id: str = "S03"

    class Config:
        frozen = True
