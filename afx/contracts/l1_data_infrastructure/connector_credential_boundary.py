"""Connector credential boundary contract."""

from pydantic import BaseModel, Field


class ConnectorCredentialBoundary(BaseModel):
    """Credential boundary for connector access."""

    connector_id: str
    credential_ref: str
    credential_type: Literal["api_key", "oauth2", "saml", "basic", "none"]
    scope: list[str]
    expiration_policy: str
    tenant_id: str
    workspace_id: str

    class Config:
        frozen = True
