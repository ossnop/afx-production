"""Lane resolution contracts."""

from pydantic import BaseModel, Field
from typing import Literal


class LaneCandidate(BaseModel):
    """A candidate lane for diagnostic ownership."""

    lane_id: str
    lane_name: str
    confidence: float
    evidence_refs: list[str] = Field(default_factory=list)


class LaneResolution(BaseModel):
    """Lane resolution produced at S04."""

    run_id: str
    tenant_id: str
    workspace_id: str
    dominant_lane: LaneCandidate
    competing_lanes: list[LaneCandidate] = Field(default_factory=list)
    excluded_confounds: list[str] = Field(default_factory=list)
    lane_sufficiency: Literal["sufficient", "insufficient", "inconclusive"] = "insufficient"
    stage_id: str = "S04"

    class Config:
        frozen = True
