"""Public-safe policy contract."""

from pydantic import BaseModel
from typing import Literal


class PublicSafePolicy(BaseModel):
    """Public-safe output policy."""

    artifact_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    approved: bool
    surfacing_level: Literal["internal_only", "review_safe", "member_safe", "public_safe"] = "internal_only"
    suppressed_fields: list[str] = []
    stage_id: str = "S08"

    class Config:
        frozen = True
