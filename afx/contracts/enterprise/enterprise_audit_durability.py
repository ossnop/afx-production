"""Enterprise audit durability contract."""

from pydantic import BaseModel


class EnterpriseAuditDurabilityContract(BaseModel):
    """Audit durability record across layers."""

    audit_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    durable: bool
    tamper_evident: bool

    class Config:
        frozen = True
