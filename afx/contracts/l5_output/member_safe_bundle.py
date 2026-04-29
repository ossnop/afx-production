"""Member-safe bundle contract."""

from pydantic import BaseModel, Field


class MemberSafeBundle(BaseModel):
    """Member-safe output bundle at S10."""

    bundle_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    artifact_ids: list[str]
    surfacing_level: str = "member_safe"
    suppressed_fields: list[str] = Field(default_factory=list)
    stage_id: str = "S10"

    class Config:
        frozen = True
