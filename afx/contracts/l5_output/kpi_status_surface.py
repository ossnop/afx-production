"""KPI status surface output contract."""

from pydantic import BaseModel
from typing import Literal


class KPIStatusSurfaceOutput(BaseModel):
    """KPI status surface in S10 output."""

    kpi_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    surfacing_level: Literal["canonical", "provisional", "bounded", "deprecated", "rejected", "no_claim"]
    stage_id: str = "S10"

    class Config:
        frozen = True
