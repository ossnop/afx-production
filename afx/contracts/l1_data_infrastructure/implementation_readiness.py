"""L1 implementation readiness contract."""

from pydantic import BaseModel
from typing import Literal


class Layer1ImplementationReadiness(BaseModel):
    """Implementation readiness state for L1."""

    connector_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    readiness: Literal["not_ready", "ready", "degraded"]
    blockers: list[str] = []
    stage_id: str = "S01"

    class Config:
        frozen = True
