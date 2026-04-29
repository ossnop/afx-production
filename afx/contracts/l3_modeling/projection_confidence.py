"""Projection confidence record."""

from pydantic import BaseModel


class ProjectionConfidenceRecord(BaseModel):
    """Confidence record for a projection."""

    scenario_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    confidence_score: float
    confidence_band_upper: float | None = None
    confidence_band_lower: float | None = None
    stage_id: str = "S07"

    class Config:
        frozen = True
