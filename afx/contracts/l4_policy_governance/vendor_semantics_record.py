"""Vendor semantics record contract."""

from pydantic import BaseModel


class VendorSemanticsRecord(BaseModel):
    """Record of vendor metric semantics."""

    vendor_name: str
    metric_name: str
    definition: str
    attribution_window_days: int | None = None
    eligibility_threshold: float | None = None
    tenant_id: str = ""

    class Config:
        frozen = True
