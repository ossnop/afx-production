"""Stub for N/A Governance Service — N/A."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class GovernanceServiceInput:
    """Input contract for N/A Governance Service."""
    run_id: str
    tenant_id: str
    workspace_id: str


@dataclass
class GovernanceServiceOutput:
    """Output contract for N/A Governance Service."""
    run_id: str
    tenant_id: str
    workspace_id: str
    stage_id: str = "N/A"


def run(ctx: GovernanceServiceInput) -> GovernanceServiceOutput:
    """Execute N/A N/A Governance Service."""
    raise NotImplementedError("N/A N/A Governance Service execution is not implemented yet")
