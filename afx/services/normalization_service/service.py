"""Stub for S02 Normalization Service — S02."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class NormalizationServiceInput:
    """Input contract for S02 Normalization Service."""
    run_id: str
    tenant_id: str
    workspace_id: str


@dataclass
class NormalizationServiceOutput:
    """Output contract for S02 Normalization Service."""
    run_id: str
    tenant_id: str
    workspace_id: str
    stage_id: str = "S02"


def run(ctx: NormalizationServiceInput) -> NormalizationServiceOutput:
    """Execute S02 S02 Normalization Service."""
    raise NotImplementedError("S02 S02 Normalization Service execution is not implemented yet")
