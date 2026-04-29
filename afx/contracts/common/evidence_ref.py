"""Evidence reference contracts."""

from pydantic import BaseModel, Field
from typing import NewType

EvidenceRef = NewType("EvidenceRef", str)


class EvidenceRefContract(BaseModel):
    """Evidence reference carried through diagnostic pipeline."""

    evidence_ref: EvidenceRef
    run_id: str
    stage_id: str
    source_snapshot_id: str
    evidence_type: str
    tenant_id: str
    workspace_id: str
    created_at: str

    class Config:
        frozen = True
