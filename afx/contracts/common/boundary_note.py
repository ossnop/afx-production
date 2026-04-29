"""Boundary note contract."""

from pydantic import BaseModel, Field


class BoundaryNote(BaseModel):
    """Boundary note carried through pipeline to output."""

    note_id: str
    stage_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    category: str
    text: str
    severity: str
    must_surface: bool = False

    class Config:
        frozen = True
