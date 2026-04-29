"""Enterprise layer access boundary contract."""

from pydantic import BaseModel


class EnterpriseLayerAccessBoundary(BaseModel):
    """Access boundary for enterprise layer."""

    layer: str
    run_id: str
    tenant_id: str
    workspace_id: str
    access_scope: list[str]
    boundary_enforced: bool

    class Config:
        frozen = True
