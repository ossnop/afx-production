---

id: evidence-uncertainty-contradiction
title: "02 Evidence Uncertainty Contradiction"
type: domain
status: active_supporting
secrecy: INTERNAL
portable: true
external_refs_allowed: false
canonical_owner: false
source_ids:
  - USER-DIR-001
  - USER-DIR-001
  - AFX-EVIDENCE-CONFIDENCE
  - AFX-CONTRADICTION-LOGIC
  - AFX-UNCERTAINTY-RULES
related:
  - 03_DOMAIN/01_Lanes_KPI_AFX
  - 04_GOVERNANCE/01_Claim_Exposure_Gates
---

# 02 Evidence, Uncertainty, and Contradiction

> Status: **active_canonical**
> Secrecy: INTERNAL
> Max lines: ~200

---

## Evidence Classes

| Class | Meaning | Claim Implication |
|---|---|---|
| **strong** | Consistent across multiple windows, high confidence | full_claim permitted |
| **acceptable** | Consistent within window, some gaps | bounded claim only |
| **bounded** | Partial evidence with known gaps | bounded claim with boundary notes |
| **weak** | Single window, low confidence | no_claim, inspect-first |
| **insufficient** | No valid evidence available | blocked |

---

## Uncertainty Classes

| Class | Trigger | Required Output |
|---|---|---|
| **resolved** | Evidence supports single hypothesis | Proceed with selected claim |
| **bounded** | Evidence supports multiple hypotheses equally | Emit bounded claim, flag alternatives |
| **mixed** | Evidence conflicts across windows | Emit review_required |
| **absent** | No evidence available | Emit no_claim |

---

## Confidence Classes

| Band | Score Range | Use |
|---|---|---|
| **high** | 0.8–1.0 | Full claim permitted when evidence supports |
| **medium** | 0.5–0.79 | Bounded claim at most |
| **low** | 0.2–0.49 | no_claim or internal_only |
| **unknown** | 0.0–0.19 | blocked |

---

## Claim Posture Rules

**Rule 1 — Contradiction Downgrades:**
```
contradiction_state = unresolved → downgrade claim_posture by one level
full_claim → bounded
bounded → no_claim
no_claim → blocked
```

**Rule 2 — Missing Evidence Caps:**
```
evidence_class = insufficient → claim_posture = blocked
evidence_class = weak → claim_posture = no_claim
```

**Rule 3 — Measurement Maturity Caps:**
```
measurement_maturity = traffic_only → claim_ceiling = bounded
measurement_maturity = not_applicable → claim_posture = internal_only or blocked
```

**Rule 4 — Bounded Claims Require Boundary Notes:**
```
claim_posture = bounded → boundary_notes[] must be non-empty
```

---

## Contradiction Rules

| Contradiction State | Required Action |
|---|---|
| **resolved** | Proceed with normal claim processing |
| **unresolved** | Downgrade claim posture; flag for review |
| **absent** | No contradiction; proceed normally |
| **material** | Block claim; emit blocked with contradiction detail |

---

## Active Action Gate

Action is **ALLOWED** only when ALL of:
1. `mechanism_result != UNRESOLVED`
2. `cause_lane_result != Unknown`
3. `rca_state != blocked`
4. `confidence >= medium`
5. `public_safe_allowed = true`
6. `contradiction_state != material`

When any condition fails:
- `action_readiness = blocked | review_required | internal_only`
- `recommendations = []`
- `forbidden_shortcuts` still surfaced (what NOT to do)

---

## Forbidden Shortcuts

`forbidden_shortcuts` are **always surfaced** regardless of action gate status:
- They prevent harmful improvisation when formal action is blocked
- They are internal operator notes only
- They are NOT public-safe

---

## Related

- [[03_DOMAIN/01_Lanes_KPI_AFX]] — Lane definitions
- [[04_GOVERNANCE/01_Claim_Exposure_Gates]] — Claim posture rules