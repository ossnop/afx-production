"""Stub for S03 Kpi Service — S03."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class KpiServiceInput:
    """Input contract for S03 Kpi Service."""
    run_id: str
    tenant_id: str
    workspace_id: str


@dataclass
class KpiServiceOutput:
    """Output contract for S03 Kpi Service."""
    run_id: str
    tenant_id: str
    workspace_id: str
    stage_id: str = "S03"


def run(ctx: KpiServiceInput) -> KpiServiceOutput:
    """Execute S03 S03 Kpi Service."""
    raise NotImplementedError("S03 S03 Kpi Service execution is not implemented yet")
