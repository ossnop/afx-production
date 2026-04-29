"""KPI direction contract."""

from pydantic import BaseModel
from typing import Literal


class KPIDirectionRecord(BaseModel):
    """KPI direction record at S03."""

    kpi_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    direction: Literal["up", "down", "flat", "unknown"]
    delta_pct: float | None = None
    confidence: float | None = None
    stage_id: str = "S03"

    class Config:
        frozen = True
