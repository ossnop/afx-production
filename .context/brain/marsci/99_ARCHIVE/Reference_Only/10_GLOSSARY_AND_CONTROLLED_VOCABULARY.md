# ---
# id: archive_10_GLOSSARY_AND_CONTROLLED_VOCABULARY
# title: Glossary and Controlled Vocabulary — Canonical Terms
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
uid: glossary-and-controlled-vocabulary
title: Glossary and Controlled Vocabulary — Canonical Terms
type: authority
status: canonical
layer: L0_VOCABULARY
tags: [vocabulary, glossary, controlled, canonical, lane, KPI-class, forbidden-synonym]
source: legacy authority file
source_section: "10_GLOSSARY_AND_CONTROLLED_VOCABULARY.md"
---

# Glossary and Controlled Vocabulary

> Canonical terminology, controlled vocabulary, canonical lane names, KPI class vocabulary, and forbidden synonym rules.

**Authority level:** L0_VOCABULARY
**Scope:** canonical terminology, controlled vocabulary, lane names, KPI class vocabulary, block-reason vocabulary, artifact vocabulary, signature-safe naming rules
**Not used for:** repo path binding, implementation proof, replacing stage-specific semantic authority

---

## 1. Purpose

This file stops:
- semantic drift caused by loose wording
- false equivalence caused by synonyms
- authority conflicts caused by inconsistent labels
- silent mutation of family, lane, class, formula, signature, confidence, and claim meanings

This file is NOT a style guide. It is a controlled vocabulary authority.

---

## 2. Vocabulary Rule

If a term is controlled here, it must be used consistently across authority files, stage specs, runtime outputs, validators, tests, reports, and public-safe surfaces.

No implementation, test, or report may introduce an alternative synonym that changes meaning silently.

---

## 3. Canonical Lane Names

The only canonical lane names are:

| Token | Description |
|-------|-------------|
| `creative` | Message, offer expression, visual hook, format |
| `signal` | Quality and integrity of the optimization signal |
| `audience` | Quality, fit, and saturation state of the user pool |
| `placement` | Environment where delivery happens |
| `auction` | Market-clearing pressure that shapes cost and delivery |
| `funnel` | Post-click system that converts attention into action |
| `measurement` | Validation overlay — integrity of event capture and attribution |

**Important:** `measurement` is a canonical lane surface, but its normal system role is trust qualification / overlay by default. This does not remove it from the canonical lane vocabulary.

**Forbidden lane substitutions when used as active truth:**
- "measurement overlay" as a replacement lane token
- "targeting" as a replacement for `audience`
- "creative hook" as a replacement for `creative`
- "traffic" as a replacement for `signal`
- "inventory" as a replacement for `placement`
- "bid system" as a replacement for `auction`
- "conversion step" as a replacement for `funnel`

These may be explanatory phrases. They may NOT replace canonical lane tokens.

---

## 4. Canonical KPI Classes

| Class | Description |
|-------|-------------|
| `raw_truth_kpi` | Direct platform metric, no formula |
| `direct_derived_kpi` | Formula applied to raw KPIs (e.g., CTR = clicks/impressions) |
| `support_gated_derived_kpi` | Derived only when support conditions are met |
| `constraint_metric` | Contextualizes other KPIs (e.g., frequency caps spend) |
| `measurement_overlay_metric` | Attribution overlay, not direct truth |

---

## 5. Claim Posture Vocabulary

| Term | Meaning |
|------|---------|
| `full_claim` | Strong evidence; high confidence; reconciled — allowed externally |
| `bounded` | Good evidence but bounded confidence or partial reconciliation |
| `no_claim` | Weak evidence or unresolved contradictions — not allowed externally |
| `internal_only` | Insufficient evidence for any external claim |
| `blocked` | Gates fail; evidence too weak or contradictory |

---

## 6. Readiness State Vocabulary

| Term | Meaning |
|------|---------|
| `ready` | All gates pass; full claim supported |
| `ready_with_boundary` | Gates pass but boundary_notes required |
| `review_required` | Gates pass but human review recommended |
| `internal_only` | Claim posture too low for external exposure |
| `blocked` | Gates fail; no claim or exposure supported |

---

## 7. Contradiction Type Vocabulary

| Type | Severity | Penalty |
|------|----------|---------|
| `directional_conflict` | Mild | -0.05 |
| `cross_kpi_conflict` | Strong | -0.15 |
| `cross_dimension_conflict` | Strong | -0.15 |
| `temporal_conflict` | Fatal | -1.00 (block all) |

---

## 8. Failure Code Series

| Code | Stage | Description |
|------|-------|-------------|
| FC-3xx | All | Required upstream output absent |
| FC-412 | S03 | family_key detected in lane-only stage |
| FC-601 | S05 | Hypothesis count exceeds 3 |
| FC-602 | S05 | Hypothesis without evidence |
| FC-603 | S05 | Hypothesis without uncertainty |
| FC-346 | S10 | Diagnosis attempted at packaging stage |

---

## 9. Evidence Confidence Band Vocabulary

| Band | Min Score | Claim Rights |
|------|-----------|--------------|
| band-4 | 0.90+ | Full claims |
| band-3 | 0.75–0.89 | Standard claims |
| band-2 | 0.60–0.74 | Bounded claims |
| band-1 | 0.45–0.59 | Inspection-ready only |
| band-0 | 0.00–0.44 | No claims |

---

## 10. Signature Naming Convention

Signatures follow mechanism-first naming: `<Originating Lane>_<Mechanism>`

Examples:
- `CREATIVE_FATIGUE_DECAY` — mechanism, not symptom
- `AUDIENCE_DILUTION_SIGNAL` — mechanism, not KPI name
- `AUCTION_PRESSURE_RISE` — mechanism, not budget amount

**Forbidden in active architecture:**
- Family-based signature names (e.g., `FAMILY_A_CONVERSION_DECAY`)
- Same-family signature bundling
- Cross-family signature aggregation

---

## Source

- `10_GLOSSARY_AND_CONTROLLED_VOCABULARY.md` (legacy authority archive)

## Related

- [[99_ARCHIVE/00_Archive_Index]]