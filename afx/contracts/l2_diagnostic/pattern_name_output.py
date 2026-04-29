"""Pattern name output contract."""

from pydantic import BaseModel
from typing import Literal


class PatternNameOutput(BaseModel):
    """Named pattern output at S05."""

    pattern_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    pattern_name: str
    pattern_category: Literal["known", "novel", "anomalous"]
    stage_id: str = "S05"

    class Config:
        frozen = True
