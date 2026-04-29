"""Override record contract."""

from pydantic import BaseModel


class OverrideRecord(BaseModel):
    """Override record for a blocked artifact."""

    override_id: str
    artifact_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    overridden_by: str
    reason: str
    stage_id: str = "S09"

    class Config:
        frozen = True
