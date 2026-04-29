"""Boundary note surface contract."""

from pydantic import BaseModel


class BoundaryNoteSurface(BaseModel):
    """Boundary note surfaced in S10 output."""

    bundle_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    note_text: str
    severity: str
    must_surface: bool = True
    stage_id: str = "S10"

    class Config:
        frozen = True
