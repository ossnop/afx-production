"""Storage routing record contract."""

from pydantic import BaseModel


class StorageRoutingRecord(BaseModel):
    """Routing record for immutable snapshot storage."""

    storage_id: str
    source_snapshot_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    storage_location: str
    retention_days: int
    created_at: str

    class Config:
        frozen = True
