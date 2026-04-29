"""Master layer failure envelope contract."""

from pydantic import BaseModel


class MasterLayerFailureEnvelope(BaseModel):
    """Failure envelope record for master layers."""

    run_id: str
    tenant_id: str
    workspace_id: str
    envelope_id: str
    failure_modes: list[str]
    handled: bool

    class Config:
        frozen = True
