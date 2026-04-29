"""Cross-layer tenant isolation contract."""

from pydantic import BaseModel


class CrossLayerTenantIsolationContract(BaseModel):
    """Cross-layer tenant isolation enforcement."""

    tenant_id: str
    workspace_id: str
    run_id: str
    layers_enforced: list[str]
    isolation_verified: bool

    class Config:
        frozen = True
