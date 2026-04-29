"""Scenario projection contract."""

from pydantic import BaseModel, Field
from typing import Literal


class ScenarioProjectionArtifact(BaseModel):
    """Frozen target-state scenario projection at S07."""

    scenario_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    projection_type: Literal["scenario_a", "scenario_b", "what_if", "forecast"]
    frozen_target_state: bool = True
    product_runtime_enabled: bool = False
    assumptions: list[str] = Field(default_factory=list)
    stage_id: str = "S07"

    class Config:
        frozen = True
