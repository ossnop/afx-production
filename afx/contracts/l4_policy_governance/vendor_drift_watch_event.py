"""Vendor drift watch event contract."""

from pydantic import BaseModel


class VendorDriftWatchEvent(BaseModel):
    """Vendor drift watch event at S08."""

    event_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    vendor_name: str
    drift_type: str
    detected_at: str
    stage_id: str = "S08"

    class Config:
        frozen = True
