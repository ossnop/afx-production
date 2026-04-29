"""Master layer determinism contract."""

from pydantic import BaseModel


class MasterLayerDeterminismContract(BaseModel):
    """Determinism guarantee record."""

    run_id: str
    tenant_id: str
    workspace_id: str
    deterministic: bool
    caveat: str | None = None

    class Config:
        frozen = True
