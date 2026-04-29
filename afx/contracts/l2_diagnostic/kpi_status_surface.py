"""KPI status surface contract."""

from pydantic import BaseModel
from typing import Literal


class KPIStatusSurface(BaseModel):
    """KPI status surface showing current state."""

    kpi_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    status: Literal["stable", "drifting", "anomalous", "insufficient_data", "no_claim"]
    direction: Literal["up", "down", "flat", "unknown"] | None = None
    confidence: float | None = None
    stage_id: str = "S03"

    class Config:
        frozen = True
