"""Pattern output policy contract."""

from pydantic import BaseModel
from typing import Literal


class PatternOutputPolicy(BaseModel):
    """Output policy governing what pattern info is surfaced."""

    pattern_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    output_permitted: bool
    surfacing_level: Literal["internal_only", "review_safe", "member_safe", "public_safe"]
    stage_id: str = "S05"

    class Config:
        frozen = True
