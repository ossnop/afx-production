# ---
# id: archive_language_guardrails
# title: Language Guardrails — Vocabulary Control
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
uid: language-guardrails
title: Language Guardrails — Vocabulary Control
type: knowledge
status: canonical
tags: [language, governance, vocabulary, public-exposure, forbidden]
source: MarSci_Engine_Consolidated_Master.md
source_section: Section E, public_exposure_contract
---

# Language Guardrails — What NOT to Say / Approved Vocabulary

> Governs the outward projection of diagnostic output. Any output that would expose proprietary internal language must be projected through a public-safe mapping layer before delivery.

---

## 11 Forbidden Public Claims

The following claims may **never** appear in any public-facing output:

1. **Root cause certainty** — "definitively caused by"
2. **Final diagnosis** — "this is the diagnosis"
3. **Complete understanding** — "we fully understand why"
4. **Attribution as fact** — "X caused Y with certainty"
5. **Resolving ambiguity as fact** — "ambiguity is resolved"
6. **Resolving contradiction as fact** — "contradiction is resolved"
7. **Confidence upgrade** — "confidence has been upgraded"
8. **Bypassing readiness gate** — claims that exceed the readiness gate
9. **Internal technical vocabulary** — lane mechanics, contradiction severity scoring
10. **Lane mechanics** — "creative lane saturation" in public output
11. **Prediction as fact** — presenting forecasts as confirmed outcomes

---

## Internal to Public-Safe Vocabulary Mapping

| Internal Term | Public-Safe Term |
|---------------|------------------|
| `auction_cost_pressure` | campaign cost change |
| `click_efficiency_drop` | engagement shift |
| `signal_integrity_issue` | conversion tracking change |
| `audience_saturation` | audience reach limit |
| `placement_quality_erosion` | placement performance change |
| `funnel_friction_rise` | checkout or conversion experience change |
| `lane_confidence` | diagnostic confidence |
| `contradiction_rate` | cross-surface inconsistency |
| `claim_scope` | allowed interpretation boundary |
| `measurement_maturity` | data availability level |
| `bounded_attribution` | attribution within limits |
| `no_claim` | no interpretation possible |
| `provisional_kpi` | candidate metric |
| `canonical_kpi` | accepted metric |

---

## Vocabulary Projection Rules

1. **Vocabulary projection** happens at S10 — Governed Packaging
2. **Public-safe rendering map** maps internal terms to public-safe equivalents
3. **Prohibited content register** lists terms that must never appear in output
4. **Leakage guard** ensures no internal technical vocabulary leaks into public output

---

## Output Mode Vocabulary Cascade

| Output Mode | Vocabulary Level |
|-------------|-----------------|
| `internal_full` | Internal technical vocabulary allowed |
| `review` | Internal with boundary notes |
| `public_safe` | Public-safe vocabulary only |
| `member` | Member-appropriate language |
| `no_claim` | Neutral observation language only |

---

## Forbidden Behaviors

- No internal weighting formulas in output
- No internal trigger logic or threshold values in output
- No internal promotion scorecard thresholds in output
- No lane scoring formulas in output
- No contradiction scoring formulas in output
- No proprietary action prioritization logic in output
- No internal drift detection parameters in output
- No raw provenance records in output

---

## Source

- `public_exposure_contract.yaml` (Section E of Consolidated Master)
- `confidence_scoring_contract.yaml`
- `contradiction_logic_contract.yaml`

## Related

- [[99_ARCHIVE/00_Archive_Index]]