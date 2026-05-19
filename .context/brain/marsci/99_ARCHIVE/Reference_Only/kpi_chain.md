# ---
# id: archive_kpi_chain
# title: KPI Chain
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
title: KPI Chain — KPIs at the End of the Spine
type: atomic
status: canonical
tags: [atomic, foundations, kpi, chain]
---

# KPI Chain

> A KPI is the **terminal node** of the spine. It aggregates upstream state. It does not emit backward. Its ruling must always trace backward to at least one originating lane.

## KPI Position on the Spine

```
Creative → Signal → Audience → Placement → Auction → Funnel → [KPI]
                                                               ↑
                                                  terminal node, read-only upstream
```

A KPI never generates its own cause. Every KPI movement is **produced by upstream lane movement** — the diagnostic task is to identify which one(s).

## KPI Grammar

Every KPI has four required attributes:

| Attribute | Required | Example |
|---|---|---|
| **Classification** | raw | direct | support | `CTR` = direct (clicks / impressions) |
| **Denominator** | defined, unit-bearing | impressions (unit-1000 for CPM) |
| **Aggregation method** | sum, mean, weighted-mean, median, etc. | weighted-mean by impressions |
| **Reconciliation rule** (if support) | tolerance + raw check | `ROAS` reconciles to revenue / spend within ±2% |

A KPI missing any attribute is **not admissible**. See [[../_meta/extensibility/candidate_kpi_register|KPI Promotion Policy]] Gate 3.

## KPI Backward Trace (the diagnostic move)

Given a KPI shift `ΔKPI`:

1. **Decompose** the KPI into its numerator and denominator deltas.
2. **Attribute** each delta to its originating lane(s).
3. **Smooth and volume-gate** each lane's reading ([[10-core-principles|Principles 5, 6, 8]]).
4. **Rule** on the dominant cause with a named mechanism ([[pattern-language|Pattern Language]]).
5. **Reconcile** using raw aggregates at each hand-off.

A backward trace that cannot identify at least one originating lane returns `unproven` — not `no change`.

## KPI Forward Projection (the planning move)

Given a planned change at lane `L`:

1. Predict each downstream lane's shift under the change.
2. Compose downstream shifts into the KPI formula.
3. Quote confidence intervals — not point estimates.
4. Run distribution-aware feasibility check.

## KPI Governance Rules

- A KPI is **never** renamed without a drift-register entry ([[../_meta/drift-register|Drift Register]]).
- A KPI's **denominator change** = new KPI proposal (full 5-gate promotion).
- A KPI shared across families must have **family-level translation rules** documented.
- Support KPIs whose reconciliation fails repeatedly are **retired**, not kept in a "yellow state".

## Anti-patterns (rejected as KPI definitions)

| Anti-pattern | Why rejected |
|---|---|
| `engagement_score` | No explicit formula, no denominator |
| `AI relevance` | No calibration, not reconcilable |
| `quality signal` | Lane-ambiguous, symptom not mechanism |
| `brand strength index` | Aggregates lanes 2–7 into a single number |

Each of these either mixes lanes or fails Raw/Direct/Support grammar.

## Related

- [[99_ARCHIVE/00_Archive_Index]]