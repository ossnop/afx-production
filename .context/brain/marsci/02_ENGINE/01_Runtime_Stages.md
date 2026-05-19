---

id: runtime-stages
title: "01 Runtime Stages"
type: engine
status: active_core
secrecy: INTERNAL
portable: true
external_refs_allowed: false
canonical_owner: false
source_ids:
  - USER-DIR-001
  - USER-DIR-001
  - AFX-BRAIN-SSOT
  - AFX-S00
  - AFX-S01
  - AFX-S02
  - AFX-S03
  - AFX-S04
  - AFX-S05
  - AFX-S06
  - AFX-S07
  - AFX-S08A
  - AFX-S08B
  - AFX-S09
  - AFX-S10
related:
  - 01_CORE/01_Principles
  - 02_ENGINE/02_Stage_Contracts
  - 02_ENGINE/03_Diagnostic_Router
---

# 01 Runtime Stages — S00–S10 Stage Model

> Status: **active_core** | Secrecy: INTERNAL | Max lines: ~250

---

## Stage Map

| Stage | Name | Layer | Ownership | Key Forbids |
|---|---|---|---|---|
| S00 | Intake Capture | L1 | edge_gateway | — |
| S01 | Normalize Validate | L1 | edge_gateway | — |
| S02 | KPI Construction | L2 | decision_service | — |
| S03 | Lane Resolution | L2 | decision_service | surface/group routing forbidden; use explicit lane only |
| S04 | Signature Pattern Resolution | L3 | decision_worker | — |
| S05 | RCA Core | L3 | decision_worker | — |
| S06 | Regime Scenario Boundary | L3 | decision_worker | — |
| S07 | Policy Claim Readiness | L4 | decision_worker | — |
| S08A | Cross Surface Reconciliation | L4 | decision_worker | cross-surface reconciliation only; no cross-domain unified claim without explicit reconciliation |
| S08B | Signature Output | L4 | decision_worker | — |
| S09 | Governed Packaging Exposure Gate | L4 | result_service | — |
| S10 | Output Orchestration | L5 | result_service | no new diagnosis/recovery logic creation |

---

## Stage Descriptions

### S00 — Intake Capture
- **Layer:** L1
- **Owner:** edge_gateway
- **Responsibility:** Capture KPI data, normalize to standard schema, attach surface metadata
- **Output:** Normalized KPI record with surface, metric, timestamp

### S01 — Normalize Validate
- **Layer:** L1
- **Owner:** edge_gateway
- **Responsibility:** Validate data completeness, freshness, measurement validity
- **Output:** Validation pass/fail with reason codes

### S02 — KPI Construction
- **Layer:** L2
- **Owner:** decision_service
- **Responsibility:** Construct KPI signals, compute movements, attach baseline context
- **Output:** KPI movement signals with direction, magnitude, variance

### S03 — Lane Resolution
- **Layer:** L2
- **Owner:** decision_service
- **Responsibility:** Map KPI signal to primary diagnostic lane
- **Output:** `primary_lane`, `lane_confidence`, `lane_candidates[]`
- **FORBID:** surface/group routing as routing key — use explicit lane name only
- **FORBID:** Multi-lane fusion at this stage

### S04 — Signature Pattern Resolution
- **Layer:** L3
- **Owner:** decision_worker
- **Responsibility:** Match lane signal to known signature patterns
- **Output:** `signature_candidate`, `winning_pattern_id`, `public_safe_pattern_name`

### S05 — RCA Core
- **Layer:** L3
- **Owner:** decision_worker
- **Responsibility:** Map signature to mechanism, generate RCA hypothesis
- **Output:** `hypotheses[]`, `primary_hypothesis`, `rca_state`, `mechanism_result`
- **UNRESOLVED:** mechanism_result=UNRESOLVED → emit `no_claim` + `inspect_first`

### S06 — Regime Scenario Boundary
- **Layer:** L3
- **Owner:** decision_worker
- **Responsibility:** Identify regime/scenario boundaries; detect structural shifts in diagnostic context
- **Output:** `regime_indicator`, `scenario_boundary_flag`, `stability_state`

### S07 — Policy Claim Readiness
- **Layer:** L4
- **Owner:** decision_worker
- **Responsibility:** Determine claim readiness and policy posture
- **Output:** `readiness_state`, `claim_posture`, `public_safe_allowed`, `measurement_maturity`

### S08A — Cross Surface Reconciliation
- **Layer:** L4
- **Owner:** decision_worker
- **Responsibility:** Reconcile diagnostic signals across multiple surfaces
- **Output:** Cross-surface reconciliation report with surface-level diagnostics
- **FORBID:** Cross-surface mixing into unified claim without explicit reconciliation
- **FORBID:** Introducing cross-domain unified diagnostic claim without S08A pass

### S08B — Signature Output
- **Layer:** L4
- **Owner:** decision_worker
- **Responsibility:** Finalize signature output bundle; ensure public-safe vocabulary compliance
- **Output:** `signature_bundle`, `public_safe_pattern_name`, `exposure_ready: true/false`

### S09 — Governed Packaging Exposure Gate
- **Layer:** L4
- **Owner:** result_service
- **Responsibility:** Final exposure gate — verify entitlement, secrecy classification, and output layer assignment before S10 orchestration
- **Output:** `exposure_decision`, `secrecy_classification`, `output_layer`, `entitlement_verified`

### S10 — Output Orchestration
- **Layer:** L5
- **Owner:** result_service
- **Responsibility:** Package and project outputs to appropriate layers (O1/O2/O3)
- **Output:** `projected_output`, `bundle`, `exposure_policy`
- **FORBID:** Creating new diagnosis or recovery logic — S10 may only repackage S09-authorized output
- **FORBID:** Introducing new diagnostic claims in derivation path

---

## Layer Summary

| Layer | Stages | Responsibility |
|---|---|---|
| L1 | S00, S01 | Intake, normalization, validation |
| L2 | S02, S03 | KPI construction, lane resolution |
| L3 | S04, S05, S06 | Signature resolution, RCA, regime boundary |
| L4 | S07, S08A, S08B, S09 | Claim readiness, cross-surface reconciliation, signature output, governed packaging |
| L5 | S10 | Output orchestration, projection |

---

## Stage Completion Rule

A stage is complete only when it emits a valid output contract matching the stage specification schema. Incomplete stages propagate `stage_status: incomplete` downstream.

---

## Related

- [[02_ENGINE/02_Stage_Contracts]] — Input/output YAML contracts per stage
- [[02_ENGINE/03_Diagnostic_Router]] — Routing logic for diagnosis
- [[03_DOMAIN/01_Lanes_KPI_AFX]] — Lane definitions and KPI rules