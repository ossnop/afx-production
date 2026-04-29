# AFX Operating Principles

**Source**: MarSci_Engine_Consolidated_Master_CANONICAL_FULL_SOURCE.md
**Authority**: REPO_PRIMARY_EXECUTION_CONTRACT
**Status**: ACTIVE
**Version**: 1.0.0

This document is the canonical source of all operating principles that govern the AFX/MarSci engine. All Python code, contracts, services, validators, and Brain files must adhere to these principles. No implementation may contradict these principles without explicit governance approval.

---

## P0 — Foundational Scope Rules

### P0.1 — Cross-Platform / Cross-Campaign / Cross-Lane Only

The engine performs cross-platform, cross-campaign, and cross-lane reconciliation only. There is no cross-family reconciliation and no same-family reconciliation in the active architecture. Family, if present, is internal classification metadata only — never a reconciliation dimension, packaging dimension, or decision scope.

### P0.2 — Architecture-Active vs Product-Active

| Scope | Architecture Status | Product-Active Status |
|---|---|---|
| Layer 1 (Data & Infrastructure) | Active | PRODUCT_SCOPE_L1 |
| Layer 2 (Core Diagnostic) | Active | Restricted / Internal |
| Layer 3 (Advanced Modeling) | Frozen — target-state contract only | NOT Product-Safe |
| Layer 4 (Policy & Governance) | Active | Restricted / Internal |
| Layer 5 (SaaS Output) | Active | Restricted / Internal |

Architecture-active does not mean product-safe output. Only PRODUCT_SCOPE_L1 is currently product-safe.

### P0.3 — No Output-First Design

No dashboard, bundle, or public-facing summary may define the diagnostic truth. Output is projection, not source.

---

## P1 — Layer Boundary Rules

### P1.1 — Layer Sequence

The engine must always preserve this sequence:

```
MASTER_LAYER_1 -> MASTER_LAYER_2 -> MASTER_LAYER_3 -> MASTER_LAYER_4 -> MASTER_LAYER_5
```

Where:
- `MASTER_LAYER_1` = data truth foundation
- `MASTER_LAYER_2` = diagnostic reasoning core
- `MASTER_LAYER_3` = advanced modeling / prediction (frozen target-state)
- `MASTER_LAYER_4` = policy, governance, readiness, and action control
- `MASTER_LAYER_5` = output assembly and projection

### P1.2 — Layer 1 Claim Boundary

Layer 1 establishes the data truth foundation. All downstream claims depend on L1 data quality and schema integrity. L1 services must not diagnose, infer root cause, or approve canonical KPI promotion.

### P1.3 — Layer 2 Claim Boundary

Layer 2 owns diagnostic reasoning core. L2 services must not upgrade claim posture or bypass the S08 policy readiness gate.

### P1.4 — Layer 3 Claim Boundary

Layer 3 is frozen target-state only unless explicitly enabled by governance. L3 output may not be exposed as live product capability. `product_runtime_enabled = False` by default.

### P1.5 — Layer 4 Claim Boundary

Layer 4 owns policy, governance, readiness, and action control. L4 services must not create new diagnostic evidence or invent root cause.

### P1.6 — Layer 5 Claim Boundary

Layer 5 owns output assembly and projection. L5 services must not diagnose, infer root cause, or approve actions.

---

## P2 — Stage Rules (S01–S10)

### P2.1 — S01: Intake Capture

S01 owns connector registry, adapter capability, credential boundary, source snapshot, source visibility state, connector execution reliability, and intake pipeline record. S01 must not diagnose, infer root cause, or construct canonical KPI claims.

### P2.2 — S02: Normalize & Validate

S02 owns normalization, schema validation, data quality, normalized snapshot, freshness/completeness/time boundary, and schema migration. S02 must not classify root cause, promote KPI to canonical, or generate output claims.

### P2.3 — S03: KPI Construction

S03 owns KPI descriptor, KPI construction, KPI formula registry, KPI dependency graph, KPI lifecycle state, lane scoring input, and measurement maturity assignment. S03 must not approve canonical promotion without governance, bypass S08 claim posture, or package output.

### P2.4 — S04: Lane Resolution

S04 owns lane-only diagnostic ownership, dominant lane, competing lanes, excluded confounds, lane sufficiency, and bounded lane trigger. S04 must not use family as active runtime dimension, route by family, package by family, or resolve diagnostic ownership by family.

### P2.5 — S05: Signature / Pattern Candidate

S05 owns classified signature candidate, pattern naming, pattern audit, dynamic descriptive candidate, and public-safe pattern projection candidate. S05 must not skip audit, expose internal formula/thresholds publicly, or package outward output directly.

### P2.6 — S06: RCA / Reconciliation

S06 owns RCA hypothesis set, cause-mechanism-effect, reconciliation, contradiction register, ambiguity register, and evidence panel. S06 must not hide contradictions, upgrade claim posture, or bypass S08.

### P2.7 — S07: Modeling / Projection

S07 owns frozen target-state projection contracts and scenario boundary. L3 is frozen target-state only. S07 must not expose forecasting as live product capability or produce budget optimization claims.

### P2.8 — S08: Policy / Readiness

S08 owns policy resolution, claim posture, readiness state, public-safe permission, review-safe/internal-only boundary, fail-closed decision, measurement maturity claim ceiling, and source visibility boundary. S08 must not create new diagnostic evidence, invent root cause, or suppress required boundary notes.

### P2.9 — S09: Action Governance

S09 owns action readiness, human review requirement, override control, recommendation permission, and action safety. S09 must not allow action without S08 claim boundary or allow no-claim override without governance trace.

### P2.10 — S10: Governed Packaging / Emission

S10 owns member-safe bundle, review-safe bundle, internal bundle, field suppression, projection audit, and output delivery manifest. S10 must not diagnose, infer root cause, create pattern identity, upgrade confidence, approve action, hide contradiction, hide boundary notes, or expose internal-only fields.

---

## P3 — KPI Rules

### P3.1 — KPI is Symptom, Not Root Cause

KPI is surface symptom. Root cause must be upstream in the system chain.

### P3.2 — KPI Lifecycle States

KPI lifecycle states in strict order:
- `candidate` — machine recommendation possible
- `provisional` — governance-reviewed but not yet canonical
- `canonical` — human governance approved
- `deprecated` — superseded but still referenced
- `rejected` — rejected during review
- `no_claim` — no claim applicable

### P3.3 — KPI Promotion Policy

Machine may recommend KPI promotion. Human governance must approve canonical promotion. Drift may downgrade automatically. No fully automatic canonical KPI promotion.

### P3.4 — Canonical KPI Requires Governed Promotion

Observed metric is not canonical KPI. Canonical KPI requires governed promotion through `PromotionScorecard` and `HITLReviewOutput`.

---

## P4 — Output Rules

### P4.1 — Three Output Layers

| Layer | Exposure | Contents |
|---|---|---|
| Output Layer 1 | `public_safe` | Summary, KPI statuses, non-proprietary surface |
| Output Layer 2 | `member_safe` | KPI descriptors, lane resolution, non-sensitive patterns |
| Output Layer 3 | `review_safe` | Full evidence, contradictions, RCA hypothesis set |

### P4.2 — Dashboard Package

S10 produces a `DashboardPackage` containing structured output fields for the dashboard surface. Dashboard package field definitions are governed by the master document.

### P4.3 — Public-Safe Rule

Public-safe output must not expose proprietary scoring internals, thresholds, internal detection formulas, raw audit refs, tenant ids, workspace ids, credentials, or private source paths.

### P4.4 — Public-Safe Rule (Specific)

Do not expose:
- Proprietary scoring internals
- Thresholds
- Internal detection formulas
- Raw audit refs
- Tenant IDs
- Workspace IDs
- Credentials
- Private source paths

---

## P5 — Knowledge Authority Rules

### P5.1 — Three-Layer Knowledge Authority

| Layer | Name | Governs |
|---|---|---|
| Layer A | External Evidence Authority | Metadata standards, ontology, provenance, data quality, governance, trustworthy AI, auditability |
| Layer B | Platform / Vendor Authority | Metric semantics, attribution windows, vendor definitions, eligibility thresholds, metric renames/deprecations, platform measurement limitations |
| Layer C | MarSci Proprietary Authority | Lane ontology, diagnostic interpretation, causal mapping, contradiction reasoning, pattern logic, action logic |

### P5.2 — Authority Separation Rules

- Layer A may not replace Layer C
- Layer B may not replace Layer A or C
- Layer C may not replace Layer B
- Governance controls override diagnostic convenience
- Vendor metric meaning governs semantics
- MarSci governs diagnostic interpretation

---

## P6 — Fail-Closed Rules

### P6.1 — Fail-Closed Default

When data quality, boundary conditions, or policy gates are not met, the stage must fail-closed. Unknown means `review_required`, `internal_only`, `bounded`, or `blocked`.

### P6.2 — Specific Fail-Closed Requirements

- Missing evidence may not be silently filled
- Missing audit path blocks audit-ready claim
- Missing tenant isolation blocks member-safe output
- Missing S08 blocks outward claim
- Missing S09 blocks action-bearing output

---

## P7 — Connector & Storage Rules

### P7.1 — Connector Registry

All active connectors must be registered with `ConnectorRegistryEntry` including credential scope, expiration policy, and tenant/workspace isolation.

### P7.2 — Tenant Isolation

Tenant isolation must be enforced at storage routing, snapshot, and audit levels. Every contract must carry `tenant_id` and `workspace_id`.

### P7.3 — Storage Routing

Storage routing must preserve immutable snapshot, replay anchor, and lineage reference. Raw source truth must not be stored only in cache/KV equivalent.

---

## P8 — Enterprise Rules

### P8.1 — Enterprise Fail-Closed Rule

Enterprise-ready claim requires final lock, audit integrity, observability, rollback, monitoring, privacy/security boundary, and release readiness.

### P8.2 — Ten-Gate Compliance

Enterprise compliance requires passing all ten gates:
1. Data Isolation
2. Schema Validation
3. KPI Governance
4. Lane Integrity
5. Audit Ready
6. Policy Gate
7. Action Governance
8. Public-Safe
9. Production Release
10. Enterprise Lock

---

## P9 — Forbidden Patterns

| ID | Pattern | Rule |
|---|---|---|
| F1 | Output-first design | No dashboard/bundle defines diagnostic truth |
| F2 | S10 diagnosis | S10 must not diagnose, infer root cause, create pattern identity, upgrade confidence, or approve action |
| F3 | L3 leakage | L3 may not be active product runtime without governance enablement |
| F4 | Policy bypass | S08 must resolve before S10; S09 must resolve before action |
| F5 | Family runtime | Family is classification metadata only — not routing, reconciliation, packaging, or decision dimension |
| F6 | KPI-as-root-cause | KPI is symptom; root cause is upstream |
| F7 | Enterprise overclaim | Enterprise-ready requires full lock + audit + observability |
