# Contract Principle Binding

**Source**: MarSci_Engine_Consolidated_Master_CANONICAL_FULL_SOURCE.md
**Authority**: REPO_PRIMARY_EXECUTION_CONTRACT
**Status**: ACTIVE
**Version**: 1.0.0

This document maps every contract group in `afx/contracts/` to the principles it must satisfy. All contracts are Python Pydantic v2 `BaseModel` subclasses. No contract may violate these principles without explicit governance override.

---

## Contract Group to Principle Binding

| Contract Group | Layer | Owns | Binds To | Field Constraints |
|---|---|---|---|---|
| `common/` | Cross-layer | Shared contracts: IDs, audit refs, evidence refs, stage quality stamps, readiness state, boundary notes, structured errors | P6.1, P7.2, P6.2 | Every contract carries `tenant_id`, `workspace_id`; `audit_ref` preserved across all layers |
| `l1_data_infrastructure/` | L1 | Connector registry, source snapshots (raw + normalized), data quality stamps, storage routing, KPI registry, lane descriptor | P1.2, P2.1, P2.2, P2.3, P2.4, P6.1, P7.1, P7.2, P7.3 | `snapshot_state` uses `Literal`; `ConnectorRegistryEntry` requires `tenant_id`; all have `run_id` |
| `l2_diagnostic/` | L2 | KPI descriptor, KPI movement, baseline record, signal filter, pattern identity, RCA hypothesis, lane resolution | P1.3, P2.3, P2.4, P2.6, P3.1, P3.2, P5.1, P6.1 | KPI descriptor uses `Literal` for lifecycle states; `RCAHypothesis` stores cause-mechanism-effect; no root-cause auto-assignment |
| `l3_modeling/` | L3 | Scenario projection, scenario assumption, scenario comparison, frozen modeling boundary, model selection record | P1.4, P2.7, P3.1, F3 | `frozen_target_state=True` default; `product_runtime_enabled=False` default; frozen boundary required |
| `l4_policy_governance/` | L4 | Policy resolution, claim posture, action readiness, public-safe policy, RBAC access policy, readiness state machine, promotion scorecard | P1.5, P2.8, P2.9, P4.1, P4.3, P5.2, P6.1, P6.2, F4 | `claim_posture` uses `Literal`; no automatic canonical promotion; `ActionReadinessRecord` requires S08 gate |
| `l5_output/` | L5 | Member-safe bundle, review-safe bundle, internal bundle, dashboard package, output layer 1/2/3, public-safe policy, output delivery manifest | P1.6, P2.10, P4.1, P4.2, P4.3, P6.1, P6.2, F1, F2 | `DashboardPackage` is output-only (no diagnosis fields); `OutputLayer1/2/3` use `Literal`; no `tenant_id` in L1 public output |
| `enterprise/` | Enterprise | Enterprise control plane, master layer→stage map, ten-gate compliance map, failure envelope, determinism record, cross-layer evidence contract | P1.1, P6.1, P8.1, P8.2 | All have `tenant_id`, `workspace_id`; `EnterpriseControlPlane` enforces L1→L5 sequence |

---

## Key Contract Field Principle Rules

### Tenant and Workspace Isolation (P7.2)

Every contract must preserve `tenant_id` and `workspace_id` unless explicitly excluded by output layer rules.

```python
class SomeL1Contract(BaseModel):
    tenant_id: str          # Required in all L1-L4 contracts
    workspace_id: str       # Required in all L1-L4 contracts
    run_id: str
```

### Literal Enums (P1, P2, P3)

Fixed-state fields must use `Literal` — not plain Python enums or strings.

```python
class KPIDescriptor(BaseModel):
    lifecycle_state: Literal["candidate", "provisional", "canonical", "deprecated", "rejected", "no_claim"]
    lane_confidence: Literal["insufficient", "partial", "sufficient", "confirmed"]
```

### No Root-Cause Auto-Assignment (P3.1, P6.1)

KPI descriptors must not auto-assign root cause. `root_cause_assigned` must be `False` by default.

```python
class KPIDescriptor(BaseModel):
    root_cause_assigned: bool = False  # P3.1: KPI is symptom, not root cause
```

### Layer 3 Frozen Boundary (P1.4, F3)

L3 contracts must set `frozen_target_state=True` and `product_runtime_enabled=False` by default.

```python
class ScenarioProjectionArtifact(BaseModel):
    frozen_target_state: bool = True           # P1.4
    product_runtime_enabled: bool = False      # F3: frozen unless governance-enabled
```

### Output Layer 1 Public-Safe (P4.3)

Output Layer 1 contracts must exclude internal fields.

```python
class OutputLayer1(BaseModel):
    kpi_summary: str                    # Public-safe only
    status: Literal["green", "yellow", "red"]
    # NO tenant_id, workspace_id, audit_ref, raw_scores
```

### Audit Reference Continuity (P6.2)

Every contract with a stage output must carry `audit_refs` for traceability.

```python
class StageOutputContract(BaseModel):
    audit_refs: list[str] = Field(default_factory=list)
    evidence_refs: list[str] = Field(default_factory=list)
```

### Fail-Closed State Propagation (P6.1)

Pipeline context contracts must carry `fail_closed_state`.

```python
class PipelineContext(BaseModel):
    fail_closed_state: bool = False
    boundary_notes: list[str] = Field(default_factory=list)
```

---

## Contract Group Coverage vs Master Document Sections

| Master Doc Section | Contract Group | Coverage Status |
|---|---|---|
| §1 (Data Infrastructure) | `l1_data_infrastructure/` | ✅ |
| §2 (Five Master Layers) | `l1_` through `l5_` + `enterprise/` | ✅ |
| §3 (KPI Evolution) | `l2_diagnostic/kpi_descriptor.py`, `l4_policy_governance/promotion_scorecard.py` | ✅ |
| §4 (Knowledge Authority) | `l2_diagnostic/` (pattern logic), `l4_policy_governance/` (authority rules) | ✅ |
| §9 (Ten Stages) | Each stage has corresponding contract group | ✅ |
| §14 (Dashboard Package) | `l5_output/dashboard_package.py` | ✅ |
| §15 (3 Output Layers) | `l5_output/output_layer.py` (`OutputLayer1/2/3`) | ✅ |
| §5A–5N (Capability Authority) | `l3_modeling/`, `l4_policy_governance/` (frozen, policy) | ✅ |

---

## Contract Validation Rules

Each contract module is validated by:

| Rule | Validator | Principle |
|---|---|---|
| All L1–L4 contracts have `tenant_id` and `workspace_id` | `validate_contract_ownership.py` | P7.2 |
| L3 contracts have `frozen_target_state=True` and `product_runtime_enabled=False` | `validate_layer3_frozen.py` | P1.4, F3 |
| L5 output contracts have no internal fields in `OutputLayer1` | `validate_public_safe_boundary.py` | P4.3 |
| KPI descriptor has `lifecycle_state` as `Literal` | Code inspection | P3.2 |
| RCA hypothesis stores mechanism-cause-effect | Code inspection | P2.6, P3.1 |
| No contract defines diagnosis logic | Code inspection | P2.10, F2 |
| All stage output contracts carry `audit_refs` | Code inspection | P6.2 |

---

## No Duplicate Contract Shapes

No service may define a local contract shape that duplicates an `afx.contracts` definition. All services must import from `afx.contracts`.

```python
# WRONG — duplicate shape
class MyLocalKPIDescriptor:
    kpi_id: str
    lifecycle_state: str

# CORRECT — import from canonical
from afx.contracts.l2_diagnostic import KPIDescriptor
```
