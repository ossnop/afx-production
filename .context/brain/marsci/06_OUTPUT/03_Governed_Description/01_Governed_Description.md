---

uid: governed-description
title: Governed Description — Template System
type: knowledge
status: canonical
tags: [output, template, governed, public_safe, boundary-notes]
secrecy: INTERNAL
source_ids:
  - USER-DIR-001

# Governed Description — Template System

> Governs how diagnostic output is described, projected, and exposed across different output modes.

---

## Template System Overview

Every diagnostic output uses a governed template that enforces:
- **public_safe_gate** — All outputs pass through public-safe filtering
- **boundary_notes** — Explicit uncertainty and claim limitations
- **vocabulary_mapping** — Internal terms translated to public-safe equivalents

---

## 3 Output Layers

### OUTPUT_LAYER_1 — Product Output (Member-Safe)

**Answers:** What changed, why it changed, inspect first, immediate action direction

**Forbidden:**
- Budget allocation
- Enterprise optimization
- Board package runtime
- Internal technical vocabulary
- Lane mechanics

### OUTPUT_LAYER_2 — Controlled Review Output

**For:** Operator/admin/analyst — inspection, review, diagnostic confidence checks

**Contains:**
- Why the system thinks this
- Contradiction state
- Ambiguity state
- Evidence supporting/limiting
- Inspect references

**Forbidden:**
- Future L2/L3 active business logic
- External exposure

### OUTPUT_LAYER_3 — Internal Artifact Output

**For:** Replay, audit, trace, recovery, internal debugging, packaging control

**Contains:**
- Full contradiction internals
- Full ambiguity internals
- Internal claim mode internals
- Raw provenance records
- Lane scoring formulas

**Forbidden:** Direct member-facing exposure

---

## Output Mode Cascade

| Output Mode | Vocabulary | Claims Allowed | Boundary Notes |
|-------------|------------|----------------|----------------|
| `internal_full` | Internal | All internal | Not required |
| `review` | Internal + boundary | Bounded claims | Required |
| `public_safe` | Public-safe only | Explicit-only claims | Required |
| `member` | Member-appropriate | Policy-defined | Required |
| `no_claim` | Neutral observation | No claims | Required |

---

## Template Fields

### Required Fields for All Outputs

1. **condition_card** — Condition identifier and mode
2. **kpi_chain** — Directional arrow format (CTR up, CVR down, etc.)
3. **boundary_notes** — Explicit claim limitations
4. **public_safe_description** — Member-safe explanation

### Evidence Context Fields

| Field | O1 | O2 | O3 |
|-------|---|----|----|
| Lane assignment | Yes | Yes | Yes |
| Confidence band | Yes | Yes | Yes |
| Evidence supporting | Yes | Yes | Yes |
| Evidence limiting | Yes | Yes | Yes |
| Contradiction state | No | Yes | Yes |
| Ambiguity state | No | Yes | Yes |
| Internal thresholds | No | No | Yes |
| Raw provenance | No | No | Yes |

---

## Public-Safe Projection Rules

1. **Vocabulary projection** — Internal terms mapped to public-safe equivalents at S10
2. **Prohibited content register** — Terms that must never appear in output
3. **Leakage guard** — No internal trigger logic, thresholds, or scoring formulas
4. **Rendering map** — Field-by-field visibility rules per output mode

---

## 13 Forbidden Claims (Internal-to-Public Exposure)

1. Root cause certainty
2. Final diagnosis
3. Complete understanding
4. Attribution as fact
5. Resolving ambiguity as fact
6. Resolving contradiction as fact
7. Confidence upgrade
8. Bypassing readiness gate
9. Internal technical vocabulary
10. Contradiction severity scoring
11. Lane mechanics
12. Prediction as fact
13. Claim scope expansion

---

## Source

- `public_exposure_contract.yaml` (Section E of Consolidated Master)
- Section 4.16 — Stage-Level Integration Requirements