"""Master layer readiness contract."""

from pydantic import BaseModel


class MasterLayerReadinessContract(BaseModel):
    """Readiness record for a master layer."""

    layer: str
    run_id: str
    tenant_id: str
    workspace_id: str
    ready: bool
    blockers: list[str] = []

    class Config:
        frozen = True
