"""Intake pipeline record contract."""

from pydantic import BaseModel, Field


class IntakePipelineRecord(BaseModel):
    """Record of intake pipeline execution."""

    intake_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    connector_id: str
    source_snapshot_id: str
    ingested_at: str
    record_count: int
    schema_version: str

    class Config:
        frozen = True
