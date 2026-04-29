"""Frozen modeling boundary contract."""

from pydantic import BaseModel
from typing import Literal


class FrozenModelingBoundary(BaseModel):
    """Frozen modeling boundary at S07."""

    scenario_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    frozen: bool = True
    governance_enabled: bool = False
    product_runtime_enabled: bool = False
    boundary_note: str | None = None
    stage_id: str = "S07"

    class Config:
        frozen = True
