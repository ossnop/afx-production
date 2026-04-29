"""KPI chain display contract."""

from pydantic import BaseModel, Field


class KPIChainDisplay(BaseModel):
    """KPI chain display for S03 output."""

    chain_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    kpi_ids: list[str]
    root_kpi_id: str
    stage_id: str = "S03"

    class Config:
        frozen = True
