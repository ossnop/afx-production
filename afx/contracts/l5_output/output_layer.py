"""Three output layer contracts."""

from pydantic import BaseModel, Field
from typing import Literal


class OutputLayer1(BaseModel):
    """Layer 1 public output."""

    output_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    surfacing_level: Literal["public_safe"] = "public_safe"
    summary: str
    kpi_statuses: list[dict] = Field(default_factory=list)
    stage_id: str = "S10"

    class Config:
        frozen = True


class OutputLayer2(BaseModel):
    """Layer 2 member-safe output."""

    output_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    surfacing_level: Literal["member_safe"] = "member_safe"
    kpi_descriptors: list[dict] = Field(default_factory=list)
    lane_resolution: dict | None = None
    stage_id: str = "S10"

    class Config:
        frozen = True


class OutputLayer3(BaseModel):
    """Layer 3 review-safe output."""

    output_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    surfacing_level: Literal["review_safe"] = "review_safe"
    full_evidence: dict | None = None
    contradictions: list[dict] = Field(default_factory=list)
    stage_id: str = "S10"

    class Config:
        frozen = True
