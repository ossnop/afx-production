"""Projection assumption record."""

from pydantic import BaseModel


class ProjectionAssumptionRecord(BaseModel):
    """Assumption record for a projection."""

    scenario_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    assumption: str
    confidence: float
    stage_id: str = "S07"

    class Config:
        frozen = True
