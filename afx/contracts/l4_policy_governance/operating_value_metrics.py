"""Operating value metrics contract."""

from pydantic import BaseModel


class OperatingValueMetrics(BaseModel):
    """Operating value metrics record."""

    metric_name: str
    value: float
    unit: str
    run_id: str
    tenant_id: str
    workspace_id: str
    stage_id: str = "S08"

    class Config:
        frozen = True
