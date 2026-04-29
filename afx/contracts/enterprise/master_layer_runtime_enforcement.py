"""Master layer runtime enforcement contract."""

from pydantic import BaseModel


class MasterLayerRuntimeEnforcement(BaseModel):
    """Runtime enforcement record for master layers."""

    run_id: str
    tenant_id: str
    workspace_id: str
    layer_enforcements: dict

    class Config:
        frozen = True
