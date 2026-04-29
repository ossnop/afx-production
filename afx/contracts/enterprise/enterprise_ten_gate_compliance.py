"""Enterprise ten-gate compliance contract."""

from pydantic import BaseModel


class EnterpriseTenGateComplianceMap(BaseModel):
    """Maps compliance state across ten gates."""

    tenant_id: str
    workspace_id: str
    run_id: str
    gate_01_data_isolation: bool = False
    gate_02_schema_validation: bool = False
    gate_03_kpi_governance: bool = False
    gate_04_lane_integrity: bool = False
    gate_05_audit_ready: bool = False
    gate_06_policy_gate: bool = False
    gate_07_action_governance: bool = False
    gate_08_public_safe: bool = False
    gate_09_production_release: bool = False
    gate_10_enterprise_lock: bool = False

    class Config:
        frozen = True
