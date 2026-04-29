"""Stage quality stamp contract."""

from pydantic import BaseModel, Field
from typing import Literal


class StageQualityStamp(BaseModel):
    """Quality stamp produced at each stage gate."""

    run_id: str
    stage_id: str
    quality: Literal["pass", "pass_with_warning", "review_required", "fail_closed"]
    produced_at: str
    tenant_id: str
    workspace_id: str
    boundary_notes: list[str] = Field(default_factory=list)

    class Config:
        frozen = True
