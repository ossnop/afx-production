"""Projection audit contract."""

from pydantic import BaseModel, Field


class ProjectionAudit(BaseModel):
    """Projection audit artifact at S10."""

    audit_id: str
    scenario_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    audit_refs: list[str] = Field(default_factory=list)
    stage_id: str = "S10"

    class Config:
        frozen = True
