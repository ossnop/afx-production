"""Storage retention and access policy contract."""

from pydantic import BaseModel


class StorageRetentionAccessPolicy(BaseModel):
    """Retention and access policy for stored snapshots."""

    policy_id: str
    tenant_id: str
    workspace_id: str
    retention_days: int
    access_scope: list[str]
    immutable: bool = True

    class Config:
        frozen = True
