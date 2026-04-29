---
title: MarSci Engine Canonical Coverage Matrix
status: proposed
mode: governance_first_bootstrap
deployability: not_deployable_to_product_runtime
owner: architecture-authority
purpose: Source-to-phase coverage matrix for MarSci Engine canonical master source
source: archives/working-drafts/marsci-engine-2026-04-29/MarSci_Engine_Consolidated_Master_CANONICAL_FULL_SOURCE.md
---

# MarSci Engine Canonical Coverage Matrix

Generated: 2026-04-29

This matrix maps every major section of the canonical master source into EPRP phase ownership.

The matrix is a blocking control. If a canonical section is not mapped here, the EPRP phase pack is incomplete.

## Coverage Rule

Each mapped section must be handled in one of these ways:

- `implement`: build the runtime or contract.
- `govern`: create authority, registry, approval, validation, or review artifact.
- `validate`: create tests, validators, audits, or evidence packs.
- `block`: explicitly keep inactive, unavailable, internal-only, or not product-safe.
- `preserve`: keep legacy/source parity without enabling runtime behavior.

Silent omission is `FAIL_CONTRACT_GAP`.

## Top-Level Canonical Coverage

| Canonical section | EPRP owner | Required handling |
|---|---|---|
| 0. Purpose & Scope | EPRP-0 | govern scope, active product boundary, forbidden behavior, canonical flow |
| 1. Data Infrastructure & Connector-Storage Flow | EPRP-1, EPRP-3, EPRP-4, EPRP-6 | implement contracts, storage routing, connector readiness, tenant isolation, audit/replay |
| 2. Five Master Layers | EPRP-0, EPRP-1, EPRP-2, EPRP-3, EPRP-4, EPRP-5, EPRP-6 | govern layer boundary, stage map, enforcement, release boundary |
| 3. KPI Evolution, Classification, and Governance | EPRP-1, EPRP-2, EPRP-6 | govern KPI lifecycle, descriptor, lane assignment, promotion, rejection, provenance |
| 4. Evidence Validation, Knowledge Authority, and Media Evolution Governance | EPRP-0, EPRP-1, EPRP-2, EPRP-6 | govern evidence authority, vendor semantics, drift, HITL, no-claim, IP safe externalization |
| 5. Canonical Glossary | EPRP-0, EPRP-1 | govern terminology and contract vocabulary |
| 5A. Pattern Naming, Classification, and Audit Authority | EPRP-1, EPRP-2, EPRP-5, EPRP-6 | implement pattern registry, classified signature, audit artifact, projection policy |
| 5B. Dynamic Descriptive, KPI Direction, and Explanation Quality Authority | EPRP-1, EPRP-2, EPRP-5, EPRP-6 | implement KPI direction, arrows, KPI chain, dynamic description, explanation quality score |
| 5C. Master Engine Integration Map | EPRP-0, EPRP-1, EPRP-2 | preserve legacy recovery map and remove legacy drift |
| 5D. Blueprint Merge and Formula System Authority | EPRP-1, EPRP-2 | implement formula registries, causal model, baselines, low-volume smoothing, significance |
| 5E. Baseline Branch, Movement Validation, Anomaly, and Signal Filtering Authority | EPRP-2, EPRP-3, EPRP-6 | implement baseline selection, denominator safety, movement validation, anomaly classes, signal filtering |
| 5F. Regime Event, Quarantine, Baseline Branch, and Context Shift Authority | EPRP-2, EPRP-3, EPRP-5, EPRP-6 | block L3 runtime unless approved; implement regime annotations/quarantine/readiness downgrade where permitted |
| 5G. Signature Formula, Classification, Scoring, Naming, Confidence, and Risk Authority | EPRP-1, EPRP-2, EPRP-5, EPRP-6 | implement signature scoring/confidence/risk flags; validate no cross-surface borrowing |
| 5H. Alert, Warning, Watchlist, Escalation, and Alert-to-Action Authority | EPRP-2, EPRP-5, EPRP-6, EPRP-7 | implement alert contracts, suppression, watchlist, escalation, public-safe projection, support handoff |
| 5I. Continuity Memory, Recurrence, Recovery, Supersession, and Runtime State Authority | EPRP-2, EPRP-3, EPRP-4, EPRP-6 | implement run lifecycle, memory boundary, TTL, conflict resolution, correction notices, replay consistency |
| 5J. Runtime Infrastructure, Freshness, Clock, Cache, Retention, Attempt, Resume, and Replay Authority | EPRP-3, EPRP-4, EPRP-6 | implement clock normalization, freshness, cache validity, retention, attempts, retry/resume, idempotency, performance budget |
| 5K. Readiness, Capability, Claim, Public Exposure, Owner Approval, and Capability Boundary Authority | EPRP-1, EPRP-5, EPRP-6, EPRP-7 | govern capability registry, owner approval, claim ceiling, public capability card, degradation/suspension |
| 5L. Evidence Context, Claim Support, Human Review, Action Plan, Output Readiness, and Action Safety Authority | EPRP-2, EPRP-5, EPRP-6, EPRP-7 | implement evidence panels, sufficiency decision, human review, inspect-first, action readiness, rollback |
| 5M. Validation, Contract Governance, Authority Binding, Drift Control, Release Readiness, and Master Contract Authority | EPRP-0, EPRP-1, EPRP-6, EPRP-7 | govern contract registry, version lock, drift detection, validator manifest, release gate |
| 5N. Legal Boundary, Regulatory Applicability, Enterprise Audit, Observability, Implementation Closure, and Final Lock Authority | EPRP-6, EPRP-7 | implement legal boundary, audit case file, integrity seal, observability, incident governance, final lock |
| Final Master System Closure Declaration | EPRP-7 | validate final closure before market launch |
| 6. Governance Artifacts Registry | EPRP-0, EPRP-1, EPRP-6 | create registry checklist and block missing artifacts |
| 7. Review Cadence and Triggers | EPRP-6, EPRP-7 | implement scheduled and event-driven review cadence |
| 8. Output Exposure Progression | EPRP-1, EPRP-5, EPRP-6, EPRP-7 | govern exposure progression and reclassification |
| 9. Ten Stages - Runtime + IO Contracts | EPRP-1, EPRP-2, EPRP-5, EPRP-6 | implement S01-S10 IO contracts and validation |
| 10. Pipeline Run - One Chain | EPRP-2, EPRP-3, EPRP-4 | implement deterministic one-chain execution and async handoff |
| 11. Legacy Regime System | EPRP-2, EPRP-6 | preserve as legacy input; do not enable unapproved L3 runtime |
| 12. Legacy KPI System | EPRP-1, EPRP-2 | preserve mapping and migrate to canonical KPI lifecycle |
| 13. Signature System | EPRP-1, EPRP-2, EPRP-5 | implement active-runtime signature grammar and public-safe translation |
| 14. Dashboard Package - Full Field Definitions | EPRP-1, EPRP-2, EPRP-5 | implement bundle fields and output layer mapping |
| 15. Three Output Layers | EPRP-1, EPRP-5, EPRP-6 | implement O1/O2/O3 projection separation |
| 16. Capability Parity - Full Table | EPRP-1, EPRP-6, EPRP-7 | validate layer capability parity before release |
| 17. Restore Order | EPRP-0, EPRP-1, EPRP-2, EPRP-3, EPRP-4, EPRP-5, EPRP-6, EPRP-7 | preserve phase order and block out-of-order implementation |
| 18. Data Flow Diagram | EPRP-1, EPRP-3, EPRP-4 | convert to deployable data-flow and binding manifest |
| 19. Current Implementation Status | EPRP-0, EPRP-1, EPRP-2, EPRP-3, EPRP-6 | preserve as status evidence; never treat status as implemented if unverified |
| 20. Legacy Archive Audit - New Capabilities Found | EPRP-1, EPRP-2, EPRP-3, EPRP-6 | convert discovered capabilities into contract backlog before implementation |

## 5A-5N Detail Coverage Gates

| Authority block | Required contracts/artifacts | Phase gates |
|---|---|---|
| 5A Pattern Naming | pattern family registry, anchor registry, behavior registry, qualifier registry, derived pattern registry, public-safe projection registry, collision rules, pattern audit log | EPRP-1 contract inventory; EPRP-2 engine tests; EPRP-5 projection tests; EPRP-6 audit tests |
| 5B Dynamic Description | KPI direction registry, favorability rules, KPI chain display, dynamic descriptive output log, explanation quality score log, explanation evaluation log | EPRP-1 contracts; EPRP-2 explanation tests; EPRP-5 copy/projection tests; EPRP-6 evaluation audit |
| 5C Integration Recovery | subsystem coverage map, legacy drift removal lock, recovery rule | EPRP-0 authority map; EPRP-1 contract extraction; EPRP-2 legacy drift tests |
| 5D Formula System | blueprint phase map, core formula registry, root variable registry, funnel registry, statistical baseline registry, smoothing registry, delta/significance registry | EPRP-1 contract extraction; EPRP-2 formula and statistical tests |
| 5E Baseline/Anomaly | baseline candidates, baseline quality score, denominator safety, movement validation, anomaly classes, signal filtering, artifact risk registry | EPRP-2 stage tests; EPRP-3 data quality tests; EPRP-6 observability/audit tests |
| 5F Regime | regime event registry, detection contract, lifecycle state, quarantine, regime-aware baseline, claim cap, severity, alert/action mapping | EPRP-2 disabled/runtime-limited behavior; EPRP-3 replay; EPRP-5 projection; EPRP-6 alerts |
| 5G Signature | canonical signature formula, truth/surface/lane ownership, calibration, readiness gate, deterministic naming compiler, scoring, confidence, risk flags | EPRP-1 contracts; EPRP-2 signature tests; EPRP-5 public-safe display; EPRP-6 audit |
| 5H Alerts | alert class/severity, urgency windows, trigger matrix, suppression, watchlist, escalation, SLA breach, feedback, public-safe projection | EPRP-2 alert output contracts; EPRP-5 UI/support exposure; EPRP-6 incident/SLO; EPRP-7 support launch |
| 5I Continuity | run lifecycle, continuity memory, fingerprint, lineage, transition log, recurrence/recovery, supersession, access boundary, TTL, conflict resolution, correction notices | EPRP-2 runtime state; EPRP-3 lineage/replay; EPRP-4 state service; EPRP-6 correction/audit |
| 5J Runtime Infra | clock normalization, freshness, snapshots, cache validity, secret boundary, retention, attempt manifest, retry/resume, idempotency, config lock, dependency state, performance budget | EPRP-3 data/runtime contracts; EPRP-4 Cloudflare runtime; EPRP-6 performance/DR |
| 5K Capability | capability registry, ownership approval, readiness gate, claim contract, public exposure, claim ceiling, dependency map, lifecycle/deprecation/suspension, public capability card | EPRP-1 inventory; EPRP-5 product flags/copy; EPRP-6 readiness validation; EPRP-7 market claims |
| 5L Evidence/Action | evidence context, trace linkage, panel, claim boundary, sufficiency decision, human review, action plan, inspect-first, EV check, action risk guard, change control, rollout, post-action monitoring | EPRP-2 evidence logic; EPRP-5 product workflow; EPRP-6 action safety; EPRP-7 support/launch |
| 5M Contract Governance | contract registry, version lock, drift detection, migration plan, authority graph, dependency map, validator matrix, execution manifest, result contract, release readiness | EPRP-0 authority; EPRP-1 contracts; EPRP-6 validators; EPRP-7 release |
| 5N Final Enterprise Lock | legal boundary, regulatory profile, enterprise readiness, audit case file, integrity seal, audit export, access control, observability, incident governance, notification, final manifest, final lock | EPRP-6 enterprise hardening; EPRP-7 production release |

## Stage Coverage Gates

| Stage | Canonical source requirement | Phase owner |
|---|---|---|
| S01 Intake Capture | source state, source snapshot, credential boundary, lineage start | EPRP-2, EPRP-3 |
| S02 Normalize & Validate | schema validation, KPI registry binding, data quality, freshness/completeness | EPRP-2, EPRP-3 |
| S03 Canonical KPI Construction | KPI lifecycle, formulas, cost boundary, measurement maturity, no 7-KPI collapse | EPRP-1, EPRP-2 |
| S04 Lane Resolution | lane-only ownership, no family active dimension, regime annotation only if allowed | EPRP-2 |
| S05 Signature & Pattern Resolution | signature candidates, dynamic candidates, classification readiness, alternative preservation | EPRP-2 |
| S06 RCA Core Construction | max 3 hypotheses, contradiction check, evidence sufficiency, no KPI-as-cause | EPRP-2 |
| S07 Regime/Predictive/Advanced Modeling | disabled unless explicitly enabled; no unapproved L3 public/runtime exposure | EPRP-0, EPRP-2, EPRP-6 |
| S08 Policy/Claim/Readiness Resolution | readiness, claim ceiling, public exposure, owner approval, no-upgrade rule | EPRP-2, EPRP-5, EPRP-6 |
| S09 Immediate Action Direction | inspect-first, action risk, EV check, authorization, rollback/post-action monitoring | EPRP-2, EPRP-5, EPRP-6 |
| S10 Governed Packaging & Emission | package only, no new diagnosis, eight bundle set, seven internal artifacts, O1/O2/O3 split | EPRP-2, EPRP-5, EPRP-6 |

## Dashboard and Output Coverage Gates

| Output artifact | Required handling |
|---|---|
| overview_bundle | EPRP-5 O1 projection, no protected internals |
| general_dashboard_bundle | EPRP-5 member-safe dashboard projection |
| dashboard_summary_bundle | EPRP-5 summary projection with confidence boundary |
| diagnostic_review_bundle | EPRP-5/EPRP-6 O2 review-safe access and RBAC |
| evidence_context_bundle | EPRP-5/EPRP-6 O2 evidence panel and trace linkage |
| internal_full_bundle | EPRP-6 O3 internal-only audit and access controls |
| public_safe_projection_bundle | EPRP-5/EPRP-7 public-safe release gate |
| action_plan_bundle | EPRP-5/EPRP-6 action safety and support workflow |
| Seven internal artifacts | EPRP-6 audit/replay and final lock evidence |

## Governance Artifact Coverage Gate

EPRP-1 and EPRP-6 must create or explicitly block every registry named in canonical section 6:

- KPI, vendor semantics, capability, promotion, deprecation, rollback, drift, provenance, compatibility, no-claim.
- Pattern family, anchor, behavior, qualifier, derived pattern, public-safe pattern projection, collision rules, pattern audit.
- KPI direction, favorability, KPI chain display, dynamic description, explanation quality, output value, data quality, workflow fit.
- Blueprint phase map, core formula registry, formula activation gate, baseline calibration, gap acceptance.

Missing registry handling is `FAIL_CONTRACT_GAP`.

## Restore Order Gate

The canonical restore order is binding:

1. L1 foundation first.
2. L2 diagnostic brain.
3. L3 prediction only after L2 and explicit governance.
4. L4 policy gatekeeping.
5. L5 output assembly.

Any phase that builds SaaS output before source truth, contract, policy, and projection gates pass is `FAIL_SCOPE_DRIFT`.

## Current Implementation Status Gate

Canonical section 19 is status evidence, not permission to claim readiness.

The following must be converted into EPRP evidence before implementation claims:

- present/missing/wrong/stubbed package detail.
- critical bugs.
- consolidated implementation status.
- implementation completion matrix.

Unverified status cannot upgrade readiness.

## Legacy Archive Capability Gate

Canonical section 20 discovered capabilities must be triaged before implementation:

- runtime freshness, retention, supersession, continuity memory.
- runtime RCA/signature/auto-description/KPI-pattern datasets.
- diagnosability artifact.
- S08 two-substage topology.
- scaffold/skipped path for empty upstream.
- observability and source visibility carry-forward.
- legal boundary documents.
- enterprise audit layer.
- validator system.
- contradiction, calibration, threshold, confidence, public exposure, and regime contracts.
- 14 engine home freeze catalog.

Each item must be either mapped to a phase deliverable, blocked, or explicitly deferred with reason.

## Coverage Completion Decision

The EPRP phase pack may be called source-covered only when:

- this matrix maps every canonical top-level section.
- each phase references the matrix.
- each phase evidence pack includes the relevant matrix rows.
- validation confirms no phase lacks required checklist, evidence pack, fail codes, exit gate, or stop condition.

