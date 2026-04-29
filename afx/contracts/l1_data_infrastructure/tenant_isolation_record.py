"""Tenant isolation record contract."""

from pydantic import BaseModel


class TenantIsolationRecord(BaseModel):
    """Tenant isolation enforcement record."""

    tenant_id: str
    workspace_id: str
    isolated: bool = True
    enforcement_point: str
    run_id: str

    class Config:
        frozen = True
