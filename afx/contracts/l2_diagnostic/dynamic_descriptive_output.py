"""Dynamic descriptive output contract."""

from pydantic import BaseModel


class DynamicDescriptiveOutput(BaseModel):
    """Dynamic descriptive output at S05."""

    output_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    pattern_id: str | None = None
    description: str
    language: str = "en"
    stage_id: str = "S05"

    class Config:
        frozen = True
