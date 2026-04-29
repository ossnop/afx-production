"""Review-safe bundle contract."""

from pydantic import BaseModel, Field


class ReviewSafeBundle(BaseModel):
    """Review-safe output bundle at S10."""

    bundle_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    artifact_ids: list[str]
    surfacing_level: str = "review_safe"
    stage_id: str = "S10"

    class Config:
        frozen = True
