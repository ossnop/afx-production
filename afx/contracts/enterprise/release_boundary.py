"""Release boundary contract."""

from pydantic import BaseModel


class MasterLayerReleaseBoundary(BaseModel):
    """Release boundary record."""

    run_id: str
    tenant_id: str
    workspace_id: str
    layer: str
    releasable: bool
    gate_status: str

    class Config:
        frozen = True
