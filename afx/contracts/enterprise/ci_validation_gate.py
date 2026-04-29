"""CI validation gate contract."""

from pydantic import BaseModel


class MasterLayerCIValidationGate(BaseModel):
    """CI validation gate record."""

    gate_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    passed: bool
    checks: dict

    class Config:
        frozen = True
