"""Human review requirement contract."""

from pydantic import BaseModel


class HumanReviewRequirement(BaseModel):
    """Human review requirement at S09."""

    requirement_id: str
    artifact_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    required: bool
    reason: str | None = None
    stage_id: str = "S09"

    class Config:
        frozen = True
