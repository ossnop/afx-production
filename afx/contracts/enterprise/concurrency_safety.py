"""Concurrency safety contract."""

from pydantic import BaseModel


class MasterLayerConcurrencySafety(BaseModel):
    """Concurrency safety record."""

    run_id: str
    tenant_id: str
    workspace_id: str
    safe: bool
    mechanism: str | None = None

    class Config:
        frozen = True
