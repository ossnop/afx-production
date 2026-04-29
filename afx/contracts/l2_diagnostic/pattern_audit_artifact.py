"""Pattern audit artifact contract."""

from pydantic import BaseModel, Field


class PatternAuditArtifact(BaseModel):
    """Audit artifact for a classified pattern."""

    pattern_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    audit_refs: list[str] = Field(default_factory=list)
    audit_passed: bool
    stage_id: str = "S05"

    class Config:
        frozen = True
