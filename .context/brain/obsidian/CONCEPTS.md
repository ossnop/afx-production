---
uid: brain-concepts
type: concepts
version: 1.0.0
created: 2026-04-30
---

# Concepts

**All concept headings in one file. Use heading links, not individual concept files.**

## Active Runtime

Active runtime is the set of services, contracts, and processes that execute the S01–S10 pipeline in real time. Active runtime does not include archived, deprecated, or legacy systems. See [[MOC_RUNTIME]]

## Python Contracts

Python contracts are Pydantic v2 models that define the shape of data exchanged between pipeline stages. All contracts live under `afx/contracts/`. Services must not define local duplicate contract shapes. See [[MOC_CORE]]

## Pydantic Contract Model

A Pydantic contract is a `BaseModel` subclass with typed fields. Use `Literal` for fixed enumerations. Preserve `tenant_id`, `workspace_id`, `run_id`, `audit_refs`, and `stage_id` across all contracts. Example:

```python
class SourceSnapshotContract(BaseModel):
    source_snapshot_id: str
    run_id: str
    tenant_id: str
    workspace_id: str
    connector_id: str
    extracted_at: str
    snapshot_state: Literal["captured", "partial", "failed", "blocked"]
```

## S01 to S10 Pipeline

The 10-stage diagnostic pipeline. Stage order is strictly enforced: S01 → S02 → S03 → S04 → S05 → S06 → S07 → S08 → S09 → S10. See [[MOC_RUNTIME]]

## Five Master Layers

1. **L1 — Data & Infrastructure**: connector-service, normalization-service, kpi-service, lane-resolution-service, signature-pattern-service
2. **L2 — Core Diagnostic**: rca-reconciliation-service
3. **L3 — Advanced Modeling / Prediction**: modeling-service (frozen target-state)
4. **L4 — Policy / Governance / Action**: policy-readiness-service, action-governance-service
5. **L5 — SaaS Output**: output-service

## L1 Data Infrastructure

Layer 1 owns connector registry, credential boundaries, source snapshots, normalization, data quality, KPI construction, lane resolution, and signature pattern detection. L1 services must not diagnose, infer root cause, or approve canonical KPI promotion.

## L2 Diagnostic

Layer 2 owns RCA hypothesis, cause-mechanism-effect chains, contradiction register, ambiguity register, and evidence panel. L2 services must not upgrade claim posture or bypass S08 policy readiness gate.

## L3 Frozen Modeling

Layer 3 modeling operates in frozen target-state only. `product_runtime_enabled = False` by default. L3 output may not be exposed as live product capability without explicit governance enablement. See [[MOC_RUNTIME]]

## L4 Policy Governance

Layer 4 owns policy resolution, claim posture, readiness state, public-safe gate, human review requirements, override records, and action governance. L4 services must not create new diagnostic evidence or invent root cause.

## L5 Output

Layer 5 owns governed packaging, field suppression, projection audit, and output delivery manifest. S10 must not diagnose, infer root cause, upgrade confidence, approve action, or hide boundary notes.

## Enterprise Control

Enterprise governance covers cross-layer tenant isolation, audit durability, determinism, failure envelope, operational survivability, concurrency safety, observability, release boundary, and CI validation gates. See `.context/00_repo_governance/authority-pack/19_REPORTING_AND_EVIDENCE_PACKAGE_STANDARD.md`

## KPI Lifecycle

KPI lifecycle states: `candidate` → `provisional` → `canonical` → `deprecated` → `rejected`. Machine may recommend promotion; human governance must approve canonical promotion. Drift may downgrade automatically. See [[MOC_RUNTIME]]

## Vendor Semantics

Vendor semantics governs metric definitions, attribution windows, eligibility thresholds, metric renames/deprecations, and platform measurement limitations. MarSci diagnostic interpretation governs lane ontology, causal mapping, contradiction reasoning, pattern logic, and action logic. Vendor and MarSci layers may not replace each other.

## Public Safe Output

Public-safe output must not expose: proprietary scoring internals, thresholds, internal detection formulas, raw audit refs, tenant ids, workspace ids, credentials, or private source paths. See [[MOC_GOVERNANCE]]

## No Family Runtime

Family must not be used as a routing, reconciliation, packaging, or decision dimension in active runtime. Family may appear only as legacy archive, migration note, or historical metadata. Active runtime is lane-only.

## S10 Packaging Only

S10 output-service packages only. It must not diagnose, infer root cause, create pattern identity, upgrade confidence, approve action, hide contradiction, hide boundary notes, or expose internal-only fields.

## Fail Closed

When data quality, boundary conditions, or policy gates are not met, the stage must fail-closed. Unknown means `review_required`, `internal_only`, `bounded`, or `blocked`. Missing evidence may not be silently filled. Missing audit path blocks audit-ready claim. Missing S08 blocks outward claim. Missing S09 blocks action-bearing output.

## Audit Ready

Every stage carries `audit_refs`. Evidence package produced at S10. Validation strategy at `.context/08_validation/00_VALIDATION_STRATEGY.md`. Validators in `afx/validators/`. See [[MOC_GOVERNANCE]]

## Production Ready

Production readiness gates defined in Enterprise Production Ready Program at `.context/12_roadmap/Enterprise Production Ready Program/`. See [[MOC_GOVERNANCE]]

## Excluded Old Repo Material

The old AFX repo was used as READ-ONLY SOURCE. Archive, draft, deprecated, working-draft, old reports, old ledgers, old Brain bloat, TypeScript runtime, and root `.obsidian/` were intentionally excluded. See [[MOC_ARCHIVE]]

## Three-Layer Knowledge Authority

- **Layer A — External Evidence Authority**: metadata standards, ontology, provenance, data quality, governance, trustworthy AI, auditability
- **Layer B — Platform / Vendor Authority**: metric semantics, attribution windows, vendor definitions, eligibility thresholds, metric renames/deprecations, platform measurement limitations
- **Layer C — MarSci Proprietary Authority**: lane ontology, diagnostic interpretation, causal mapping, contradiction reasoning, pattern logic, action logic

Rules: Layer A may not replace Layer C. Layer B may not replace Layer A or C. Layer C may not replace Layer B. Governance controls override diagnostic convenience.
