"""RCA hypothesis contracts."""

from pydantic import BaseModel, Field
from typing import Literal


class RCAHypothesis(BaseModel):
    """Single RCA hypothesis at S06."""

    hypothesis_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    cause: str
    mechanism: str
    effect: str
    confidence: float
    evidence_refs: list[str] = Field(default_factory=list)
    stage_id: str = "S06"

    class Config:
        frozen = True


class RCAHypothesisSet(BaseModel):
    """Set of RCA hypotheses at S06."""

    hypothesis_set_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    hypotheses: list[RCAHypothesis]
    reconciliation_state: Literal["open", "reconciled", "contradicted", "ambiguous"]
    stage_id: str = "S06"

    class Config:
        frozen = True
