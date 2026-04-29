"""Advanced model boundary note."""

from pydantic import BaseModel


class AdvancedModelBoundaryNote(BaseModel):
    """Boundary note for advanced modeling output."""

    scenario_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    boundary: str
    severity: str
    stage_id: str = "S07"

    class Config:
        frozen = True
