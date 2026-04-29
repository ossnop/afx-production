"""AFX runtime configuration."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class RuntimeConfig:
    """Global runtime configuration for AFX."""

    tenant_isolation_enforced: bool = True
    audit_durability_required: bool = True
    fail_closed_by_default: bool = True
    l3_product_runtime_enabled: bool = False
    vendor_drift_watch_enabled: bool = True
    public_safe_strict_mode: bool = True


config = RuntimeConfig()
