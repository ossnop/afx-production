"""Field suppression record contract."""

from pydantic import BaseModel


class FieldSuppressionRecord(BaseModel):
    """Field suppression record at S10."""

    bundle_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    field_name: str
    reason: str
    stage_id: str = "S10"

    class Config:
        frozen = True
