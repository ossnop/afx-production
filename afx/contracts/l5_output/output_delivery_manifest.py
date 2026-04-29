"""Output delivery manifest contract."""

from pydantic import BaseModel, Field


class OutputDeliveryManifest(BaseModel):
    """Delivery manifest for S10 output."""

    manifest_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    bundle_ids: list[str]
    delivery_channel: str
    delivered_at: str | None = None
    stage_id: str = "S10"

    class Config:
        frozen = True
