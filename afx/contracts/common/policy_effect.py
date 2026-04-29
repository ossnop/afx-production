"""Policy effect and readiness state contracts."""

from pydantic import BaseModel, Field
from typing import Literal


class RequiredPolicyEffect(BaseModel):
    """Required policy effect at a given stage."""

    stage_id: str
    effect: Literal[
        "none",
        "informational",
        "warning",
        "review_required",
        "blocked",
        "action_blocked",
    ]
    reason: str | None = None

    class Config:
        frozen = True
