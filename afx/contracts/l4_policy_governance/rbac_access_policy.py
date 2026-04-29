"""RBAC access policy contract."""

from pydantic import BaseModel


class RBACAccessPolicy(BaseModel):
    """RBAC access policy for an artifact."""

    artifact_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    allowed_roles: list[str]
    denied_roles: list[str] = []
    stage_id: str = "S08"

    class Config:
        frozen = True
