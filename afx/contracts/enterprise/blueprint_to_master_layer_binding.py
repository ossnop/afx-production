"""Blueprint to master layer binding contract."""

from pydantic import BaseModel


class BlueprintToMasterLayerBinding(BaseModel):
    """Binds blueprint to master layer."""

    blueprint_id: str
    layer: str
    run_id: str
    tenant_id: str
    workspace_id: str

    class Config:
        frozen = True
