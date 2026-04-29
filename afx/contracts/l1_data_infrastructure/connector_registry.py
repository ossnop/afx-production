"""Connector registry contract."""

from pydantic import BaseModel, Field
from typing import Literal


class ConnectorRegistryEntry(BaseModel):
    """Registry entry for an active connector."""

    connector_id: str
    connector_name: str
    connector_type: Literal["paid_search", "paid_social", "paid_display", "video", "audio", "dooh", "organic", "email", "affiliate", "comparison"]
    status: Literal["active", "inactive", "suspended", "deprecated"]
    owner_team: str
    credential_ref: str
    created_at: str
    tenant_id: str
    workspace_id: str

    class Config:
        frozen = True
