"""KPI descriptor contract."""

from pydantic import BaseModel, Field
from typing import Literal


class KPIDescriptor(BaseModel):
    """KPI descriptor produced at S03."""

    kpi_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    kpi_name: str
    source_field: str
    formula_ref: str | None = None
    kpi_type: Literal["observed", "derived", "ratio", "rate", "index"]
    measurement_maturity: Literal["raw", "candidate", "provisional", "canonical", "deprecated"] = "raw"
    stage_id: str = "S03"

    class Config:
        frozen = True
