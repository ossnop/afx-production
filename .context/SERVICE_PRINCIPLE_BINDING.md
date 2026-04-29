# Service Principle Binding

**Source**: MarSci_Engine_Consolidated_Master_CANONICAL_FULL_SOURCE.md
**Authority**: REPO_PRIMARY_EXECUTION_CONTRACT
**Status**: ACTIVE
**Version**: 1.0.0

This document maps every service to the principles it must adhere to. Every service directory contains `README.md` which declares its stage ownership, input/output contracts, forbidden responsibilities, and fail-closed rules. This document provides the cross-cutting binding view.

---

## Service-to-Principle Binding Matrix

| Service | Stage | Layer | Owns | Binds To | Forbidden Principles |
|---|---|---|---|---|---|
| connector_service | S01 | L1 | Connector registry, adapter capability, credential boundary, source snapshot, source visibility, connector execution reliability, intake pipeline record | P1.2, P2.1, P6.1, P7.1, P7.2, F1 | P2.1 (no diagnose), P2.1 (no root cause inference), P3.4 (no canonical KPI claim) |
| normalization_service | S02 | L1 | Normalization, schema validation, data quality, normalized snapshot, freshness/completeness/time boundary, schema migration | P1.2, P2.2, P6.1, P7.2 | P2.2 (no root cause), P3.3 (no canonical promotion), P4 (no output claims) |
| kpi_service | S03 | L1 | KPI descriptor, KPI construction, KPI formula registry, KPI dependency graph, KPI lifecycle, lane scoring input, measurement maturity | P1.2, P2.3, P3.1, P3.2, P3.3, P3.4, P6.1, P6.2 | P3.3 (no canonical without governance), P4 (no S08 bypass), P4 (no output packaging) |
| lane_resolution_service | S04 | L1 | Lane-only diagnostic ownership, dominant lane, competing lanes, excluded confounds, lane sufficiency, bounded lane trigger | P0.1, P1.2, P2.4, P6.1, F5 | F5 (no family as routing/reconciliation/packaging/decision dimension) |
| signature_pattern_service | S05 | L1 | Classified signature candidate, pattern naming, pattern audit, dynamic descriptive candidate, public-safe pattern projection candidate | P1.2, P2.5, P4.1, P4.3, P5.1, P6.1 | P2.5 (no audit skip), P4.3 (no internal formula exposure), P4.1 (no direct outward packaging) |
| rca_reconciliation_service | S06 | L2 | RCA hypothesis set, cause-mechanism-effect, reconciliation, contradiction register, ambiguity register, evidence panel | P1.3, P2.6, P3.1, P5.1, P5.2, P6.1, P6.2, F4 | F4 (no S08 bypass), P5.2 (no claim posture upgrade), P2.6 (no contradiction hiding) |
| modeling_service | S07 | L3 | Frozen target-state projection contracts, scenario boundary | P1.4, P2.7, P3.1, P6.1, F3 | F3 (no live product exposure), P2.7 (no budget optimization claims), P1.4 (frozen=True default) |
| policy_readiness_service | S08 | L4 | Policy resolution, claim posture, readiness state, public-safe permission, review-safe/internal-only boundary, fail-closed decision, measurement maturity ceiling, source visibility boundary | P1.5, P2.8, P4.1, P4.3, P5.2, P6.1, P6.2, F4 | P2.8 (no new diagnostic evidence), P2.8 (no root cause invention), P2.8 (no boundary note suppression) |
| action_governance_service | S09 | L4 | Action readiness, human review requirement, override control, recommendation permission, action safety | P1.5, P2.9, P6.1, F4 | F4 (no action without S08), P2.9 (no governance-trace-free override) |
| output_service | S10 | L5 | Member-safe bundle, review-safe bundle, internal bundle, field suppression, projection audit, output delivery manifest | P1.6, P2.10, P4.1, P4.2, P4.3, P6.1, P6.2, F1, F2, F3 | F1 (no output-first design), F2 (no diagnose/root cause/confidence upgrade/action approval), F3 (no L3 leakage) |
| storage_service | — | Infra | Storage routing, retention/access policy, immutable snapshot, replay anchor, lineage reference | P7.2, P7.3, P6.1 | P7.3 (no cache-only storage), P7.2 (no scope skip) |
| audit_service | — | Infra | Append-only audit, audit durability, traceability | P6.1, P6.2, P8.1 | P6.1 (no silent audit failure), P6.2 (no audit-ready without replay) |
| governance_service | — | Infra | Vendor semantics, KPI promotion governance, drift governance, public-safe rules, RBAC, release gate, enterprise readiness | P3.3, P3.4, P4.3, P5.1, P5.2, P6.1, P8.1, P8.2 | P3.3 (no fully automatic promotion), P5.2 (no authority layer substitution), P4.3 (no internal exposure) |

---

## Stage-to-Stage Principle Constraints

| From Stage | To Stage | Constraint | Principle |
|---|---|---|---|
| S01 | S02 | Source snapshot must be `captured` or `captured_with_warning` before normalization | P6.1 (fail-closed) |
| S02 | S03 | Schema must be validated; data quality must be established before KPI construction | P1.2, P6.1 |
| S03 | S04 | KPI lifecycle state must be `candidate` or higher before lane resolution | P3.2, P3.3 |
| S04 | S05 | Lane sufficiency must be `sufficient` before signature detection | P2.4 |
| S05 | S06 | Pattern audit must pass before RCA | P2.5, P5.1 |
| S06 | S07 | Contradiction register must be resolved or documented before modeling | P2.6, P5.1 |
| S07 | S08 | L3 frozen boundary must be `frozen=True` before policy gate | P1.4, F3 |
| S08 | S09 | Claim posture must be non-none before action governance | P2.8, F4 |
| S09 | S10 | Action readiness must be `ready` before governed packaging | P2.9, F4 |
| Any | Any | `fail_closed_state=True` propagates to all subsequent stages | P6.1 |

---

## Orchestrator Principle Enforcement

The orchestrator (`run_pipeline.py`) enforces these cross-cutting principles:

| Principle | Enforcement |
|---|---|
| P1.1 Layer sequence | `STAGE_ORDER = ["S01", ..., "S10"]` enforced in `stage_router()` |
| P6.1 Fail-closed propagation | `fail_closed_state` carried forward; any `True` propagates |
| P7.2 Tenant isolation | `tenant_id` and `workspace_id` carried in `PipelineContext` |
| P8.1 Enterprise fail-closed | `audit_refs`, `evidence_refs` carried in `PipelineContext` |

---

## Validator Principle Enforcement

| Validator | Principles Enforced |
|---|---|
| `validate_stage_io.py` | P1.1, P2.1–P2.10 (S01–S10 service existence and README presence) |
| `validate_no_s10_diagnosis.py` | P1.6, P2.10, F1, F2 (S10 packaging-only, no diagnosis) |
| `validate_no_family_runtime.py` | P0.1, F5 (no family as runtime dimension) |
| `validate_layer3_frozen.py` | P1.4, F3 (L3 frozen default, no product_runtime_enabled=True) |
| `validate_public_safe_boundary.py` | P4.3 (public-safe output rules) |
| `validate_contract_ownership.py` | P1 (all services import from `afx.contracts`) |
| `validate_repo_shape.py` | P0.3 (no TypeScript, no output-first design artifacts) |
| `validate_brain.py` | All MOC/Goverance principles (8-file minimal Brain) |
