---
uid: moc-runtime
type: MOC
version: 1.0.0
created: 2026-04-30
---

# MOC — Runtime

**S01 to S10 pipeline, orchestrator, and service ownership.**

## Stage Order

```
S01 → S02 → S03 → S04 → S05 → S06 → S07 → S08 → S09 → S10
```

## Pipeline Stages

| Stage | Name | Layer | Service |
|---|---|---|---|
| S01 | Intake / Connector | L1 | connector-service |
| S02 | Normalization | L1 | normalization-service |
| S03 | KPI Enrichment | L1 | kpi-service |
| S04 | Lane Resolution | L1 | lane-resolution-service |
| S05 | Signature Pattern | L1 | signature-pattern-service |
| S06 | RCA Reconciliation | L2 | rca-reconciliation-service |
| S07 | Modeling | L3 | modeling-service |
| S08 | Policy Readiness | L4 | policy-readiness-service |
| S09 | Action Governance | L4 | action-governance-service |
| S10 | Output | L5 | output-service |

## Orchestrator

`afx/services/orchestrator/run_pipeline.py` preserves stage order and carries forward:
- `run_id`
- `tenant_id`
- `workspace_id`
- `audit_refs`
- `evidence_refs`
- `quality_stamp`
- `policy_effect`
- `boundary_notes`
- `fail_closed_state`

## Service Ownership

Each service owns its stage contract. Services may not diagnose, infer root cause, upgrade confidence, approve action, or hide boundary notes outside their defined responsibilities.

## Fail-Closed Rule

At every stage, if data quality, boundary conditions, or policy gates are not met, the stage must fail-closed. No silent pass. No partial output without a `captured_with_warning` state.

## What Is NOT Active Runtime

- [[CONCEPTS#No Family Runtime]] — family must not be an active runtime dimension
- [[CONCEPTS#L3 Frozen Modeling]] — S07 modeling is frozen target-state only
- [[CONCEPTS#Public Safe Output]] — S10 output must not expose product-safe forecasting unless governance explicitly enables it

See [[MOC_CORE]] for contract-first rules.
