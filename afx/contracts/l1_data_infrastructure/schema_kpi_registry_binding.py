"""Schema-to-KPI registry binding contract."""

from pydantic import BaseModel, Field


class Layer1SchemaKPIRegistryBinding(BaseModel):
    """Binds a schema field to a KPI in the registry."""

    binding_id: str
    source_snapshot_id: str
    schema_field: str
    kpi_canonical_id: str | None = None
    run_id: str
    tenant_id: str
    workspace_id: str
    stage_id: str = "S02"

    class Config:
        frozen = True
