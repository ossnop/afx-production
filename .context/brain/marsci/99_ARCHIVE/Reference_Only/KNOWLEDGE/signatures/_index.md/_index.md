---

uid: signatures-index
title: Signatures — Knowledge Surface
type: moc
status: canonical
tags: [moc, signatures, pattern, diagnostic, knowledge]
secrecy: INTERNAL
---

# 09 · Signatures

> Named mechanism patterns — the point where KPI co-movement becomes diagnostically meaningful.

## What a Signature Is

A **signature** is not:
- A symptom (e.g., "CTR_DROP")
- A KPI by itself
- A final business decision

A **signature** IS:
- A named mechanism pattern
- Identifies repeatable KPI patterns
- Ties patterns to plausible causal mechanisms
- Narrows likely root-cause lane
- Separates look-alike patterns

## Complete Signature Taxonomy

### By Lane

| Lane | Signatures |
|---|---|
| **Creative** | Creative Fatigue, Curiosity Trap, Intent Mismatch, Novelty Exhaustion |
| **Signal** | Signal Density Decay, Event Integrity Break, Weak Intent Signal |
| **Audience** | Audience Dilution, Audience Drift, Cohort Drift, Quality Mix Shift |
| **Placement** | Reels Placement Inversion, Placement Quality Erosion, Channel Shift |
| **Auction** | Auction Drift, Ranking Pressure, Competition Spike |
| **Funnel** | Funnel Leak, Landing Page Friction, Checkout Friction |

## KPI Pairing Rules

| Rule | KPIs Required | When Used |
|---|---|---|
| **3KPI** | Minimum viable pattern | Standard detection, clear mechanism |
| **4KPI** | Extended pattern | When 3KPI is ambiguous or cross-lane |
| **5KPI** | Full funnel pattern | Funnel diagnosis requiring stage-by-stage evidence |

**Role taxonomy:**
- **CAUSE** — primary driver (e.g., spend, reach, frequency)
- **MECHANISM** — transmission signal (e.g., CPM, CPC, CVR)
- **EFFECT** — downstream outcome (e.g., conversions, CPA, revenue)

## S04 → S05 → S06 Chain

```
S04 — Lane Resolution
  Input:  KPI movements from S03
  Output: Dominant lane + lane evidence
  Role:   Determines which lane owns the diagnosis

S05 — Signature & Pattern Resolution
  Input:  S04 lane + KPI movements
  Output: Signature candidate (matched to registry)
  Role:   Converts lane evidence into a named mechanism pattern

S06 — RCA & Reconciliation
  Input:  S05 signature + S04 lane + KPI movements
  Output: RCA hypotheses + action recommendations
  Role:   Builds causal interpretation from signature
```

## Signature Composition

Every signature follows:

```
{family}__{lane}[__{secondary_lane}]__{mechanism}__{signature}[__{qualifier}]
```

**Example:**
```
paid_media__creative__asset_fatigue__creative_fatigue
paid_media__auction__auction_pressure__auction_drift
paid_media__funnel__funnel_friction__funnel_leak
```

## Registry Knowledge

The signature system is built on two registries:

1. **signature_token_registry** — defines all known signature patterns with KPI composition, mechanism IDs, semantic tokens, and priority weights
2. **signature_composition_registry** — defines composition rules, naming formula, required fields, and validation constraints

## Knowledge Authority Files

- [[SIGNATURE_SYSTEM|SIGNATURE_SYSTEM]] — **Complete knowledge authority** for the signature system (Sections C1-C11)
- [[SIGNATURE_COMPOSITION_SPEC|Authority: Signature Composition Spec]] — Formal naming contract
- [[PAID_MEDIA_SIGNATURE_REGISTRY|Authority: Signature Registry]] — Active signature registry

## Related

- [[../06_Lanes/_index|06 · Lanes]] — The causal lane system that signatures are anchored to
- [[../08_Stages/_index|08 · Stages]] — S04, S05, S06 runtime stages where signatures are detected