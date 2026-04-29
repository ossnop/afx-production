"""Data quality and schema state contract."""

from pydantic import BaseModel, Field
from typing import Literal


class DataQualitySchemaState(BaseModel):
    """Data quality and schema state at normalization."""

    source_snapshot_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    schema_valid: bool
    quality_score: float | None = None
    validation_errors: list[str] = Field(default_factory=list)
    stage_id: str = "S02"

    class Config:
        frozen = True
