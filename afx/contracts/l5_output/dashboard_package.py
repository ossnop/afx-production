"""Dashboard package field definitions contract."""

from pydantic import BaseModel, Field


class DashboardPackage(BaseModel):
    """Dashboard package at S10 output."""

    package_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    surfacing_level: str
    fields: list[str]
    kpi_ids: list[str]
    boundary_notes: list[str] = Field(default_factory=list)
    stage_id: str = "S10"

    class Config:
        frozen = True
