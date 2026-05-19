# ---
# id: archive_causal_system_model
# title: Causal System Model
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
title: Causal System Model
type: atomic
status: canonical
tags: [atomic, foundations, model, dag]
---

# Causal System Model

> Formal structure of the spine as a directed acyclic graph (DAG). This note states the model, not the prose. For the prose, see [[causal-chain-reasoning|Causal Chain Reasoning]].

## Definitions

- **Node** — a lane (causal slot). There are exactly 7.
- **Edge** — a handoff from one lane to the next, carrying a declared variable set.
- **Variable** — a single measurable quantity emitted by exactly one lane (lane purity, [[10-core-principles|Principle 2]]).

## Node Set `N`

```
N = { Creative, Signal, Audience, Placement, Auction, Funnel, KPI }
```

Cardinality is fixed. Adding a node requires a chain extension proposal ([[../_meta/extensibility/new_media_onboarding|New Media Onboarding]], Check 6). Rarely invoked.

## Edge Set `E`

```
E = {
  Creative  → Signal,
  Signal    → Audience,
  Audience  → Placement,
  Placement → Auction,
  Auction   → Funnel,
  Funnel    → KPI
}
```

Six edges. No backward edges. No lane-skip edges (skips must be expressed as mediated paths with every intermediate lane named).

## DAG Properties

- **Acyclic**: no `x → ... → x`.
- **Directional**: every edge flows toward KPI.
- **Connected**: every node has a path to KPI.
- **Lane-pure**: each variable is assigned to exactly one node.

A graph that violates any of these is not a valid causal model and its output is rejected at QA.

## Variable Assignment Rule

For variable `v` with candidate lane `L`:

```
v ∈ L  iff  v measures the causal slot of L
              AND  v is not derivable purely from downstream lanes.
```

The "not derivable from downstream" clause prevents lane-leakage (e.g., calling a funnel metric an "audience" metric just because it partitions by audience segment).

## Handoff Rule

Each edge `L₁ → L₂` declares:

- **Handoff variables** — what `L₁` must emit for `L₂` to operate.
- **Reconciliation rule** — raw-aggregate check at the boundary.
- **Violation signature** — the named mechanism if the handoff is degraded (e.g., `Creative → Signal` degraded ⇒ `Low Signal Capture`).

## Chain as a Ruling Template

A diagnostic ruling walks the DAG:

```
Observed KPI shift
  ← Funnel (which conversion step moved?)
  ← Auction (did win-rate, CPM, pacing shift?)
  ← Placement (did placement mix shift?)
  ← Audience (did reached audience composition shift?)
  ← Signal  (did signal capture / intent shift?)
  ← Creative (did the creative diversity / hook shift?)
```

A ruling that stops before reaching the originating lane is incomplete. A ruling that asserts a cause without a traversed path is invalid.

## Chain as a Planning Template

Forward walk: fix Creative → resulting Signal → admissible Audience → feasible Placement → expected Auction behavior → forecast Funnel → forecast KPI.

If any forward step breaks (e.g., Creative implies a Signal that the placement cannot capture), the plan is infeasible.

## DAG Invariants (ontology guardrails)

| Invariant | Violation ⇒ | Enforcement |
|---|---|---|
| Node count = 7 | New node | Chain-extension proposal |
| Edge set fixed | New edge | Chain-extension proposal |
| Lane purity | Lane-mixed variable | Decomposition required |
| Acyclic | Backward inference | Ruling rejected |
| KPI is terminal | KPI emits to another lane | Model rejected |

## Related

- [[causal-chain-reasoning]]
- [[10-core-principles]]
- [[kpi-chain]]
- [[root-variables]]
- [[../06_Lanes/_index]]

## Related

- [[99_ARCHIVE/00_Archive_Index]]