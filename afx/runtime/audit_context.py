"""AFX audit context utilities."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class AuditContext:
    """Audit context carried through pipeline."""

    run_id: str
    tenant_id: str
    workspace_id: str
    stage_id: str
    audit_refs: list[str] = field(default_factory=list)
    evidence_refs: list[str] = field(default_factory=list)
    metadata: dict[str, Any] = field(default_factory=dict)

    def add_audit_ref(self, ref: str) -> None:
        """Add an audit reference."""
        self.audit_refs.append(ref)

    def add_evidence_ref(self, ref: str) -> None:
        """Add an evidence reference."""
        self.evidence_refs.append(ref)
