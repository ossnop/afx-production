"""Stub for N/A Storage Service — N/A."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class StorageServiceInput:
    """Input contract for N/A Storage Service."""
    run_id: str
    tenant_id: str
    workspace_id: str


@dataclass
class StorageServiceOutput:
    """Output contract for N/A Storage Service."""
    run_id: str
    tenant_id: str
    workspace_id: str
    stage_id: str = "N/A"


def run(ctx: StorageServiceInput) -> StorageServiceOutput:
    """Execute N/A N/A Storage Service."""
    raise NotImplementedError("N/A N/A Storage Service execution is not implemented yet")
