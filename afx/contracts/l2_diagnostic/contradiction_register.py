"""Contradiction register contract."""

from pydantic import BaseModel, Field


class ContradictionRegister(BaseModel):
    """Register of contradictions found at S06."""

    register_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    contradictions: list[dict] = Field(default_factory=list)
    resolution: str | None = None
    stage_id: str = "S06"

    class Config:
        frozen = True
