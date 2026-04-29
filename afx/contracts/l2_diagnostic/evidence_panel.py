"""Evidence panel contract."""

from pydantic import BaseModel, Field


class EvidencePanel(BaseModel):
    """Evidence panel assembled at S06."""

    panel_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    evidence_refs: list[str] = Field(default_factory=list)
    hypothesis_id: str | None = None
    stage_id: str = "S06"

    class Config:
        frozen = True
