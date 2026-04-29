"""Connector adapter capability contract."""

from pydantic import BaseModel, Field
from typing import Literal


class ConnectorAdapterCapability(BaseModel):
    """Capability surface of a connector adapter."""

    connector_id: str
    adapter_version: str
    supported_metrics: list[str]
    supported_segmentations: list[str]
    supported_attribution_windows: list[int]
    freshness_guarantee_seconds: int | None = None
    rate_limit_requests_per_minute: int | None = None
    tenant_id: str
    workspace_id: str

    class Config:
        frozen = True
