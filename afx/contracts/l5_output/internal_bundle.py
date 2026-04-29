"""Internal bundle contract."""

from pydantic import BaseModel, Field


class InternalBundle(BaseModel):
    """Internal output bundle at S10."""

    bundle_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    artifact_ids: list[str]
    surfacing_level: str = "internal_only"
    stage_id: str = "S10"

    class Config:
        frozen = True
