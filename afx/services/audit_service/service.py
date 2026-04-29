"""Stub for N/A Audit Service — N/A."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class AuditServiceInput:
    """Input contract for N/A Audit Service."""
    run_id: str
    tenant_id: str
    workspace_id: str


@dataclass
class AuditServiceOutput:
    """Output contract for N/A Audit Service."""
    run_id: str
    tenant_id: str
    workspace_id: str
    stage_id: str = "N/A"


def run(ctx: AuditServiceInput) -> AuditServiceOutput:
    """Execute N/A N/A Audit Service."""
    raise NotImplementedError("N/A N/A Audit Service execution is not implemented yet")
