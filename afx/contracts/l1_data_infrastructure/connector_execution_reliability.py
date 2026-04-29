"""Connector execution reliability contract."""

from pydantic import BaseModel, Field
from typing import Literal


class ConnectorExecutionReliabilityContract(BaseModel):
    """Reliability record for a connector execution run."""

    connector_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    execution_state: Literal["success", "partial", "failed", "throttled", "auth_failed"]
    success_rate_pct: float | None = None
    avg_latency_ms: int | None = None
    error_count: int = 0
    sampled_at: str

    class Config:
        frozen = True
