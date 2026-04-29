"""L1 audit replay traceability contract."""

from pydantic import BaseModel


class Layer1AuditReplayTraceability(BaseModel):
    """Audit replay traceability for L1."""

    run_id: str
    tenant_id: str
    workspace_id: str
    source_snapshot_id: str
    replay_anchor: str
    trace_id: str
    stage_id: str = "S01"

    class Config:
        frozen = True
