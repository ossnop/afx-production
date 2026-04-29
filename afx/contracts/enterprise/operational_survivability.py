"""Operational survivability contract."""

from pydantic import BaseModel


class MasterLayerOperationalSurvivability(BaseModel):
    """Operational survivability record."""

    run_id: str
    tenant_id: str
    workspace_id: str
    survivable: bool
    failure_recovery_steps: list[str]

    class Config:
        frozen = True
