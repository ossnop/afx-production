---

uid: layer-boundary-rules
title: Layer Boundary Rules — L1/L2/L3 Separation and Stage Ownership
type: architecture
status: active_canonical
layer: L0
purpose: "authoritative layer boundary rules: L1 diagnostic operations, L2 decision intelligence, L3 enterprise intelligence; defines ownership, claim rights, and forbidden couplings"
source: afx/.context/02_architecture/01_LAYER_BOUNDARY_RULES.md
tags: [architecture, layers, L1, L2, L3, boundary, ownership, L0]
secrecy: INTERNAL
---

# 01_LAYER_BOUNDARY_RULES.md
Status: authoritative architecture lock
Scope: repository-wide layer boundaries, ownership rules, allowed flows, forbidden couplings, and phase-safe implementation limits
Audience: user, repo-governor, enterprise-boundary-auditor, implementation-builder, future contributors, reviewers
Last updated: 2026-04-15
Applies to: MARSCI-DIAGNOSTICS/cross-platform-intel

## 0. Governing sentence

This repository must operate as one coherent multi-layer system with one active analytical truth path:

reviewed data
→ Layer 1 governed diagnostic truth
→ Layer 2 downstream decision intelligence
→ Layer 3 downstream enterprise intelligence

Each layer has a different owner, different artifact class, different claim rights, and different implementation boundary. No file, route, service, package, or page may blur those boundaries.

---

## 1. Why this file exists

This file exists to prevent the exact failure modes that previously caused structural drift:

- Stage 10 being treated as a dumping ground for future logic
- UI pages becoming hidden business-logic owners
- Layer 2 being faked as "bigger Layer 1 cards"
- Layer 3 leaking into current implementation prematurely
- raw or reviewed storage being treated as member-safe truth
- multiple services or folders owning the same business concern
- route-to-contract ambiguity
- cross-layer mutations that destroy trust and auditability
- deploy bundles coupling across layers without explicit design

---

## 2. Core architectural law

The system is not:
- one giant dashboard
- one giant output layer
- one monolithic service
- one repository where every page can read any runtime artifact
- one place where future enterprise logic can be mixed into current product logic

The system is:
- a reviewed-data intake boundary
- a governed Layer 1 analytical runtime
- a downstream Layer 2 decision layer
- a downstream Layer 3 enterprise layer
- a plan-aware and role-aware SaaS surface set
- a secrecy-aware and deploy-aware enterprise architecture

If a proposed implementation weakens that model, it is disallowed unless superseded by an ADR.

---

## 3. Canonical system sequence

The only valid high-level system sequence is:

External source / upload / sheet / manual structured input
→ connector + intake admission
→ reviewed storage
→ Stage 00 intake boundary
→ Stage 01 authority gate
→ Stage 02 semantic binding
→ Stage 03 lane scope resolution
→ Stage 04 raw truth compilation
→ Stage 05 derived evidence
→ Stage 06 diagnosis
→ Stage 07 packaging
→ Stage 08A reconciliation
→ Stage 08B signature / condition resolution
→ Stage 09 readiness / expression / claim gate
→ Stage 10 Layer 1 output orchestration
→ persisted Layer 1 result artifacts
→ result-service retrieval
→ Layer 1 member/admin-safe views

Then only after Layer 1 truth exists:

persisted Layer 1 result artifacts
+ historical context
+ spend / budget / outcome support context
→ decision-service / decision-worker
→ persisted Layer 2 decision artifacts
→ Layer 2 member/admin-safe views

Then only after Layer 1 + Layer 2 + enterprise context exists:

persisted Layer 1 history
+ Layer 2 decision history
+ enterprise finance / reconciliation / entity context
→ enterprise-intel-service
→ persisted Layer 3 enterprise artifacts
→ entitled enterprise/admin-safe views

Anything outside this sequence must be treated as invalid until explicitly approved.

---

## 4. Layer definitions

### 4.1 Layer 1 — Diagnostic Operations

Purpose:
- answer what changed
- answer why it changed
- answer what should be inspected first
- answer what immediate action direction follows
- produce governed diagnostic truth at campaign-speed

Primary users: campaign managers, media buyers, performance analysts

Primary owner: engine-core through Stage 10, result persistence, result-service retrieval

Primary artifact class: diagnostic bundles, diagnostic summary artifacts, analysis records, member-safe and admin-safe diagnostic output projections

Layer 1 is the only active analytical layer in the current runtime.

### 4.2 Layer 2 — Decision Intelligence

Purpose:
- answer what should be done with budget
- answer how much to change
- answer when to act
- answer what the likely outcome is if the action is taken

Primary users: marketing directors, heads of performance, senior managers

Primary owner: decision-service, decision-worker, scenario-core, decision-core

Primary artifact class: Budget Decision Brief, scenario comparison bundle, predicted outcome range, risk flags, decision trace summary

Layer 2 is downstream from Layer 1 and must consume governed Layer 1 truth. It must not redefine diagnostic truth.

### 4.3 Layer 3 — Enterprise Marketing Intelligence

Purpose:
- answer where money is leaking
- answer what reconciled ROI truth exists
- answer what should be defended to CFO / board
- answer enterprise allocation and finance-level optimization questions

Primary users: CMO, CFO, VP Marketing, enterprise marketing ops

Primary owner: enterprise-intel-service, enterprise-intel-core, finance-core

Primary artifact class: Marketing Financial Statement, Board Proof Package, Budget Optimization Plan, Money Leak Audit, enterprise summary bundles

Layer 3 is future phase only unless explicitly activated by phase change and governance approval.

---

## 5. The non-negotiable Layer 1 boundary

Layer 1 ends at governed diagnostic output.

That means the final responsibility of Layer 1 is:
- transform reviewed input into governed diagnostic truth
- package that truth safely
- persist it for retrieval
- expose it through approved Layer 1 retrieval surfaces

Layer 1 does not extend into:
- scenario simulation
- decision recommendation percentages
- budget increase/decrease recommendation ownership
- enterprise board reporting
- finance reconciliation
- long-window portfolio optimization

If a proposed field, service, or page requires those things, it is not Layer 1.

---

## 6. Stage 10 boundary rule

Stage 10 is the Layer 1 governed output boundary and nothing beyond that.

Stage 10 may own: Overview bundle, General Dashboard bundle, Diagnostic Review bundle, Evidence & Context bundle, dashboard summary bundle, public-safe Layer 1 projection, internal full Layer 1 bundle, analysis-record handoff structure for downstream consumers.

Stage 10 may not own: Layer 2 recommendation engine behavior, Layer 2 scenario calculation behavior, Layer 2 budget change percent logic, Layer 2 timing recommendation logic, Layer 3 board package logic, Layer 3 MFS logic, Layer 3 finance or reconciliation logic, long-window cross-entity optimization logic.

Any attempt to solve future needs by adding more logic into Stage 10 is a direct architecture violation.

---

## 7. Downstream consumption rule

Downstream layers may consume upstream truth. They may not mutate upstream truth.

Layer 2 may: read persisted Layer 1 bundles, read analysis records, read historical Layer 1 runs, combine Layer 1 truth with budget history, spend history, and approved contextual signals, emit its own decision artifacts.

Layer 2 may not: rewrite Layer 1 bundle content, relabel Layer 1 signatures, treat speculative decisioning as if it were diagnostic truth, change Layer 1 confidence semantics, backfill Stage 10 fields with decision-only logic.

Layer 3 may: read Layer 1 history, read Layer 2 history, combine those with enterprise financial and reconciliation inputs, emit enterprise artifacts.

Layer 3 may not: rewrite Layer 1 or Layer 2 artifacts as if they were its own, collapse enterprise results back into Layer 1 page truth, inject enterprise logic into current-phase member surfaces by convenience.

---

## 8. Claim-right separation

Every layer has different claim rights.

### 8.1 Layer 1 claim rights
Layer 1 may claim: diagnosed condition, likely pattern, likely mechanism, evidence-supported causal reading, inspect-first direction, action direction at diagnostic level, confidence and trust bounds at diagnostic level.

Layer 1 may not claim: exact budget percentage recommendation, precise scenario-based spend change outcome, enterprise reconciled ROI truth, board-defensible finance outputs.

### 8.2 Layer 2 claim rights
Layer 2 may claim: budget action recommendation, timing recommendation, scenario comparison, predicted outcome range, decision confidence and invalidation conditions.

Layer 2 may not claim: enterprise financial statement truth, reconciled board-proof ROI unless explicitly sourced from Layer 3-capable context and approved downstream logic.

### 8.3 Layer 3 claim rights
Layer 3 may claim: reconciled ROI truth, money leak classification, finance-level rollups, enterprise portfolio optimization outputs, board-appropriate proof packages.

Layer 3 claims are not allowed in current active runtime scope.

---

## 9. Input boundary rules

### 9.1 raw source boundary
No raw connector payload, raw uploaded file, or raw external response may feed Stage 01 directly.

Every inbound source must pass through: parsing, mapping, normalization, reviewed storage or approved reviewed equivalent, Stage 00 intake boundary.

### 9.2 reviewed storage boundary
Reviewed storage is the boundary between intake and diagnostics.

Reviewed storage may be used as: upstream source for S00, protected historical support input, protected replay input if approved.

Reviewed storage may not be used as: member-facing diagnostic truth, direct source for diagnostic pages, substitute for governed Stage 10 output.

### 9.3 page truth boundary
Diagnostic pages must read governed Layer 1 outputs, not raw reviewed rows.

Decision pages must read governed Layer 2 outputs, not raw Layer 1 runtime internals.

Enterprise pages, when activated, must read governed Layer 3 outputs, not ad hoc aggregation from UI or cross-service shortcuts.

---

## 10. Ownership boundary rules by repository zone

### 10.1 apps/**
apps own: page composition, user interaction flow, page-level orchestration, rendering of approved contracts, plan-aware and role-aware view logic using approved service responses.

apps do not own: diagnostic truth generation, scenario or forecast truth generation, enterprise reconciliation truth generation, direct storage access to protected analytical internals, hidden duplication of service logic.

### 10.2 services/**
services own: runtime service entrypoints, API boundaries, orchestration within their ownership zone, request validation, response shaping, service-local error behavior, service-local audit hooks where applicable.

services do not own: page rendering, cross-layer ownership theft, business logic that belongs to another service without ADR approval.

### 10.3 packages/**
packages own: shared domain logic, contracts and DTOs where appropriate, reusable computation cores, shared mappers and validators within a defined ownership zone.

packages do not own: direct page routing, hidden service orchestration, unbounded cross-layer convenience wrappers that create mixed truths.

### 10.4 db/**
db owns: schema definitions, migrations, fixtures, seed policy, persistent structure definitions.

db does not own: service business logic, exposure logic, plan logic, secrecy policy logic directly.

### 10.5 infra/**
infra owns: topology, deploy bundles, environment separation, Cloudflare primitive mapping, cutover manifests, secret metadata structures only.

infra does not own: runtime business logic, product logic, member-facing output semantics.

### 10.6 policies/**
policies own: secrecy rules, tenancy rules, RBAC rules, export projection rules, audit durability rules, retention/deletion rules, idempotency rules, data-lifecycle rules.

policies do not own: feature logic, UI copy, route rendering behavior directly.

---

## 11. Route-to-contract boundary rules

One page = one main data contract. One route = one primary truth owner.

### 11.1 Layer 1 routes
Layer 1 routes must map to Layer 1 contracts only. They may consume secondary supporting contracts only if clearly subordinate and still within Layer 1 truth.

### 11.2 Layer 2 routes
Layer 2 routes must map to Layer 2 contracts only. They may reference Layer 1 outputs indirectly through decision-service-owned response shapes, not by importing raw Layer 1 internals into the page.

### 11.3 Layer 3 routes
Layer 3 routes, when activated, must map to Layer 3 contracts only.

Forbidden: one page rendering two competing primary truths, one route serving both Layer 1 and Layer 2 primary contracts, page-level recomposition that effectively creates a new unofficial layer, UI importing protected contract variants that exceed the route's audience class.

---

## 12. Service ownership matrix — boundary version

### 12.1 edge-api
Owns: auth resolution, workspace resolution, plan resolution, role resolution, route gating, idempotency boundary, safe routing to downstream services, exposure shaping at service gateway level, denial / not-allowed / locked responses at gateway level.

Does not own: diagnostic computation truth, decision computation truth, enterprise finance truth.

### 12.2 intake-service
Owns: uploads, sheets ingestion, connector admission orchestration, reviewed storage admission orchestration.

Does not own: diagnostic pages, decision outputs, enterprise outputs.

### 12.3 result-service
Owns: retrieval of persisted Layer 1 result artifacts, Layer 1 page-safe retrieval, Layer 1 result history retrieval.

Does not own: Layer 2 decision generation, Layer 3 enterprise generation.

### 12.4 decision-service
Owns: Layer 2 retrieval and sync orchestration, Budget Decision Brief assembly, scenario request handling, budget timing/change recommendation assembly.

Does not own: Stage 10 ownership, raw Layer 1 mutation, Layer 3 finance logic.

### 12.5 decision-worker
Owns: async Layer 2 compute, scenario jobs, forecast or recalculation jobs within Layer 2 scope, long-running decision compute tasks, job status tracking where worker-owned, deterministic run manifest generation for async jobs where required.

Does not own: public/member routing, auth, plan truth, Layer 1 page truth.

### 12.6 enterprise-intel-service
Phase-frozen by default.

When activated, owns: Layer 3 artifact assembly, board package generation, financial statement generation, enterprise optimization outputs.

Does not own: Layer 1 mutation, Layer 2 mutation, current-phase rollout by stealth.

### 12.7 audit-service
Owns: append-only audit writes, audit retrieval for entitled admin/internal use, export trace support, critical activity trace support.

Does not own: business outputs as product truth.

### 12.8 export-service
Owns: governed export projection, file generation, signed delivery lifecycle, export-class-specific formatting.

Does not own: decisioning logic, hidden access escalation.

---

## 13. Allowed cross-layer dependencies

Allowed dependency direction is only topologically downward from source truth to downstream interpretation.

Allowed: Layer 2 depends on persisted Layer 1 outputs, Layer 3 depends on persisted Layer 1 and Layer 2 outputs, member app depends on approved service contracts, services depend on packages in their approved domain, policy and context files govern implementation zones.

Not allowed: Layer 1 depending on Layer 2 for its diagnostic truth, Layer 1 pages depending on Layer 3 finance outputs, packages secretly depending on page-level logic, public/member app depending directly on protected runtime packages, downstream services rewriting upstream truth.

---

## 14. Forbidden mixed-truth patterns

The following patterns are architecture violations:

1. "temporary" Layer 2 logic inserted into Stage 10 because it is faster
2. UI page calculating recommendation outputs locally without decision-service ownership
3. Layer 1 contract widened to include Layer 2 decision fields
4. Layer 3 placeholder widgets surfaced in active member routes
5. reviewed storage rows rendered as if they were Stage 10 truth
6. shared helper file containing Layer 1 + Layer 2 + Layer 3 logic for convenience
7. one folder simultaneously owning page contracts, runtime logic, and policy rules
8. one service returning member-safe and internal-full artifacts without clearly separated contract classes
9. a feature reading across multiple layers and inventing a new unofficial "combined truth"
10. historical context injected into diagnostic pages in a way that changes their ownership semantics without service review

---

## 15. Deploy bundle boundary rules

Every meaningful runtime concern must fit a deploy bundle. No change may create hidden cross-bundle coupling without explicit design.

Expected bundle classes: public-surface bundle, member-surface bundle, admin-surface bundle, intake-plane bundle, diagnostic-plane bundle, decision-plane bundle, audit-export-plane bundle, enterprise-plane bundle (disabled until phase activation).

---

## 16. Phase boundary rules

### 16.1 Current allowed phase behavior
Allowed now: Layer 1 hardening, Layer 2 architecture lock, Layer 2 contract lock, Layer 2 service skeletons in approved zones, Layer 3 placeholders clearly marked non-active, repo structure, policy structure, infra structure, validation structure.

### 16.2 Current forbidden phase behavior
Forbidden now: active Layer 3 product rollout, finance-core as active business truth, board package runtime, enterprise rollups as active feature logic, uncontrolled feature velocity that predates governance lock, new mixed-truth shortcuts that bypass structural hardening.

---

## 17. Data readiness boundary

Layer boundaries are not only code boundaries. They are also claim-right and data-readiness boundaries.

### 17.1 Layer 1 readiness
Layer 1 requires: reviewed input, diagnostic admissibility, governed expression safety.

Layer 1 may operate with media truth even when richer business outcome truth is absent, subject to coverage and confidence limits.

### 17.2 Layer 2 readiness
Layer 2 requires: Layer 1 persisted truth, sufficient outcome-supporting context, decision-support admissibility, explicit downgrade or lock behavior when readiness is insufficient.

Layer 2 is invalid if it makes quantified recommendation claims without sufficient readiness.

### 17.3 Layer 3 readiness
Layer 3 requires: long-window history, enterprise financial context, reconciliation context, enterprise admissibility.

Layer 3 must remain unavailable if that readiness does not exist.

---

## 18. Final enforced rules

These rules are absolute unless explicitly superseded by an ADR:

1. reviewed data enters diagnostics only through Stage 00
2. Stage 10 is Layer 1 boundary only
3. Layer 2 is downstream and service-owned
4. Layer 3 is future phase only unless explicitly activated
5. one page = one main data contract
6. one service = one truth owner
7. one layer may consume upstream truth but may not mutate it
8. no duplicate active implementations
9. no mixed-truth convenience files
10. no member/public direct import of protected runtime internals
11. no deployless file placement
12. no phase leakage by stealth

---

## 19. Final sentence

If a proposed change makes the system easier to code but harder to explain, audit, secure, deploy, or govern across Layer 1–3, it violates this file and must not proceed.