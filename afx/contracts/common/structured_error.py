"""Structured error contracts."""

from pydantic import BaseModel, Field
from typing import Literal


class StructuredError(BaseModel):
    """Structured error emitted at any pipeline stage."""

    error_id: str
    stage_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    code: str
    message: str
    severity: Literal["info", "warning", "error", "critical"]
    phase: Literal[
        "intake", "normalization", "kpi", "lane_resolution",
        "signature", "rca", "modeling", "policy", "action", "output"
    ] | None = None
    detail: dict | None = None

    class Config:
        frozen = True
