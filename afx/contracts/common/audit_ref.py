"""Audit reference contracts."""

from pydantic import BaseModel, Field
from typing import NewType

AuditRef = NewType("AuditRef", str)


class AuditRefContract(BaseModel):
    """Carried through all pipeline stages for traceability."""

    audit_ref: AuditRef
    run_id: str
    stage_id: str
    tenant_id: str
    workspace_id: str
    written_at: str
    hash_chain_prev: str | None = None
    payload_digest: str | None = None

    class Config:
        frozen = True
