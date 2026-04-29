"""Dynamic descriptive audit artifact contract."""

from pydantic import BaseModel, Field


class DynamicDescriptiveAuditArtifact(BaseModel):
    """Audit artifact for dynamic descriptive output."""

    output_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    audit_refs: list[str] = Field(default_factory=list)
    audit_passed: bool
    stage_id: str = "S05"

    class Config:
        frozen = True
