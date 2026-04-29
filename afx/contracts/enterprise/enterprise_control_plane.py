"""Enterprise control plane contract."""

from pydantic import BaseModel, Field


class EnterpriseControlPlane(BaseModel):
    """Enterprise-level control plane record."""

    control_id: str
    tenant_id: str
    workspace_id: str
    run_id: str
    controls: list[str] = Field(default_factory=list)
    status: str = "active"

    class Config:
        frozen = True
