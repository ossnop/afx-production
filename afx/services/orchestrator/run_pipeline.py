"""AFX Pipeline Orchestrator — S01 through S10."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

STAGE_ORDER = ["S01", "S02", "S03", "S04", "S05", "S06", "S07", "S08", "S09", "S10"]


@dataclass
class PipelineContext:
    """Carried through all pipeline stages."""

    run_id: str
    tenant_id: str
    workspace_id: str
    audit_refs: list[str] = field(default_factory=list)
    evidence_refs: list[str] = field(default_factory=list)
    quality_stamp: str | None = None
    policy_effect: str | None = None
    boundary_notes: list[str] = field(default_factory=list)
    fail_closed_state: bool = False
    stage_outputs: dict[str, Any] = field(default_factory=dict)


def run_pipeline(ctx: PipelineContext) -> PipelineContext:
    """Run the full S01–S10 diagnostic pipeline."""
    raise NotImplementedError("S01 connector execution is not implemented yet")


def stage_router(stage_id: str, ctx: PipelineContext) -> PipelineContext:
    """Route execution to the appropriate stage handler."""
    if stage_id not in STAGE_ORDER:
        raise ValueError(f"Unknown stage: {stage_id}. Must be one of {STAGE_ORDER}")
    raise NotImplementedError(f"Stage {stage_id} routing is not implemented yet")
