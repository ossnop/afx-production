"""Schema migration contract."""

from pydantic import BaseModel, Field


class SchemaMigrationContract(BaseModel):
    """Schema migration record between versions."""

    migration_id: str
    source_snapshot_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    from_schema_version: str
    to_schema_version: str
    fields_added: list[str] = Field(default_factory=list)
    fields_removed: list[str] = Field(default_factory=list)
    stage_id: str = "S02"

    class Config:
        frozen = True
