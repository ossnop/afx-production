"""Ambiguity register contract."""

from pydantic import BaseModel, Field


class AmbiguityRegister(BaseModel):
    """Register of ambiguities found at S06."""

    register_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    ambiguities: list[dict] = Field(default_factory=list)
    stage_id: str = "S06"

    class Config:
        frozen = True
