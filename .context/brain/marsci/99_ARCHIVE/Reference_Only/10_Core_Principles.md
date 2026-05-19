# ---
# id: archive_10_Core_Principles
# title: Ten Core Principles
# type: reference
# status: archive_only
# domain: archive
# portable: true
# external_refs_allowed: false
# source_origin: archived
# source_file: local_only
# aliases: []
# related: []
# ---

---
title: Ten Core Principles
type: atomic
status: canonical
tags: [atomic, foundations, principles]
---

# Ten Core Principles

> The ten rules that govern operation of the causal chain. Every note, formula, signature, and ruling in the brain must satisfy these ten. A violation is not a preference — it invalidates the artifact.

## Relationship to the Spine

These principles are the rules of the spine defined in [[causal-chain-reasoning|Causal Chain Reasoning]]. Principle 7 (Chain Continuity) is a direct restatement of the spine. Principles 1, 2, 4 protect the chain's semantics. Principles 3, 5, 6, 8 protect the chain's measurement integrity. Principles 9, 10 protect the chain's evolution.

## The Ten

### 1. Causality over Correlation

A metric movement is a **claim about a cause**. Do not infer from correlation without ruling out confounders, reverse causation, and coincidence. Diagnostics must name the mechanism — not describe the co-movement.

- Evidence layer: experimental (A/B, incrementality) > quasi-experimental (synthetic control, DiD) > observational.
- Rule: if the mechanism cannot be named, the ruling is `unproven`, never `caused by`.

### 2. Lane Separation — a Lane is a Causal Slot, not a KPI Bucket

Every variable lives in **exactly one** lane: `creative | signal | audience | placement | auction | funnel | measurement`. A KPI that mixes lanes (e.g., an "engagement-intent composite") is not a lane member — it is a derived indicator and must be decomposed into lane-pure constituents before it is admitted.

See [[../06_Lanes/_index|06 · Lanes]].

### 3. Raw → Direct → Support Reconciliation

All measurable quantities classify as:

- **Raw** — directly emitted by the source system, no derivation.
- **Direct** — deterministically computed from ≥2 raw metrics.
- **Support** — volume-gated / confidence-gated; requires reconciliation against raw aggregates within tolerance.

A number that cannot be classified is not admissible. Reconciliation failure > tolerance ⇒ the number is rejected (not "adjusted").

### 4. Signature = Mechanism, not Symptom

A pattern name states **why** a system behaves that way, not **what** it looks like. "CTR drop" is a symptom; "Audience saturation with creative fatigue" is a mechanism. Symptom-named signatures are rejected at pattern naming.

See [[pattern-language|Pattern Language]] and [[../09_Signatures/_index|09 · Signatures]].

### 5. Distribution-Aware Statistics

Do not summarize a distribution with its mean alone. Report shape (median, IQR, skew, kurtosis) before drawing a ruling. A KPI with heavy tails that is judged on average is a judgment error, not a data error.

### 6. Time-Series Smoothing Before Judgment

Never judge a single day. Apply declared smoothing (e.g., 7-day centered, EWMA-λ, STL decomposition) before calling a shift. The smoothing method is part of the ruling metadata.

### 7. Chain Continuity

The chain is acyclic and directional: `Creative → Signal → Audience → Placement → Auction → Funnel → KPI`. No lane may emit into an upstream lane. No ruling may skip lanes without explicit mediation statement. See [[causal-chain-reasoning|Causal Chain Reasoning]].

### 8. Volume-Gated Interpretation

Every support metric has a minimum volume threshold below which its value is `unstable` (not `low`). Readings below threshold are suppressed from rulings and flagged in the drift register if they persist.

### 9. Authority Hierarchy L0–L4

Authority is tiered but never supersedes academic evidence. See [[../_meta/truth_resolution_policy|Truth Resolution Policy]]:

- L0 scientific knowledge (peer-reviewed, standards bodies)
- L1 operational formulas (reconciled)
- L2 governance meta (taxonomy, freeze protocol)
- L3 family/branch detail
- L4 pattern & signature catalog

A higher-tier artifact does not override lower-tier evidence when the lower tier cites stronger academic proof. Filename is never evidence.

### 10. Non-Destructive Evolution

Source files are never deleted. Losing versions on drift arbitration are demoted to `source_alternates::` for traceability. Deprecation is a status change, not a removal. See [[../_meta/extensibility/promotion_pipeline|Promotion Pipeline]] for how evolution is admitted without breaking the chain.

### 11. Meta-Chain Causality — Paid is Upstream, Not Sole Core

Families form a **causal chain across** families, not a hierarchy of core-plus-supplements:

```
paid_media → owned_earned_measurement → marketplace_commerce / brand_commerce_crm → app_product_lifecycle
```

`paid_media` carries temporal precedence (upstream stimulus + Mental Availability), but each downstream family is an **independent causal node** — mediator (owned/earned), Physical Availability (marketplace), identity-resolved conversion (CRM), or retention realization (app). A ruling that attributes a downstream KPI directly to `paid_media` without examining intermediate mediators is a Principle-1 violation (selection bias, per CausalMMM).

**Upstream-first diagnosis is mandatory.** When diagnosing a downstream KPI (e.g., CLV drop), walk the meta-chain backward *before* inspecting internal mechanisms.

Academic anchor: CausalMMM (Gong et al., 2024); Binet & Field IPA; Ehrenberg-Bass (Mental × Physical Availability); Double Jeopardy Law. See [[causal-meta-chain|Causal Meta-Chain]].

### 12. Triangulated Measurement Truth

No single measurement method — **MMM**, **MTA**, or **Incrementality** — is authoritative alone. Each has blind spots (MMM: low-granularity; MTA: user-level but privacy-constrained; Incrementality: gold-standard but narrow-window). A causal verdict of `caused by` requires agreement across **≥2 methods**; `unproven` otherwise. Economic KPIs (iROAS, LTV, CAC) must be triangulated; single-method economic claims are rejected.

Corollary — **Registry Closure**: every KPI reported in a ruling must resolve to one entry in [[../03_Formulas/_index|03 · Formulas]]. A KPI absent from the registry does not exist in the system.

Academic anchor: Google Modern Measurement Playbook + Meridian (2024-2025); Google Trifecta framework.

## How a Ruling Must Reference the Principles

A canonical ruling must cite, inline:

- Which principle(s) govern the ruling.
- What evidence satisfies the principle.
- Which principle any conflicting claim **failed**.

Example ruling stub:

> **Ruling**: CPA rise on Campaign-X is caused by audience saturation (mechanism: frequency-capped reach exhausted, creative diversity index < 0.3).
> **Principles invoked**: 1 (mechanism named), 2 (audience + creative lanes, no mixing), 4 (signature is mechanism-named), 6 (7-day EWMA applied), 8 (impressions > min-volume).

## Related

- [[causal-chain-reasoning]]
- [[causal-system-model]]
- [[kpi-chain]]
- [[pattern-language]]
- [[../_meta/truth_resolution_policy]]

## Related

- [[99_ARCHIVE/00_Archive_Index]]