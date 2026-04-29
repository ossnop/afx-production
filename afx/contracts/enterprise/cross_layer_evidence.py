"""Cross-layer evidence contract."""

from pydantic import BaseModel, Field


class CrossLayerEvidenceContract(BaseModel):
    """Cross-layer evidence chain record."""

    evidence_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    layer: str
    evidence_refs: list[str] = Field(default_factory=list)

    class Config:
        frozen = True
