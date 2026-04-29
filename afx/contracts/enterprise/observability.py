"""Observability contract."""

from pydantic import BaseModel


class MasterLayerObservabilityContract(BaseModel):
    """Observability record for master layers."""

    run_id: str
    tenant_id: str
    workspace_id: str
    telemetry_enabled: bool
    trace_ids: list[str] = []

    class Config:
        frozen = True
