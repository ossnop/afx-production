---

id: claim-exposure-gates
title: "01 Claim Exposure Gates"
type: governance
status: active_core
secrecy: INTERNAL
portable: true
external_refs_allowed: false
canonical_owner: false
source_ids:
  - USER-DIR-001
  - USER-DIR-001
  - AFX-UNCERTAINTY-RULES
  - AFX-VALIDATION-POSITIONING
related:
  - 04_GOVERNANCE/02_Entitlement_Recovery_Gates
  - 04_GOVERNANCE/03_Secrecy_Classification
  - 06_OUTPUT/01_Output_Projection
---

# 01 Claim Exposure Gates

> Status: **active_canonical**
> Secrecy: INTERNAL
> Max lines: ~200

---

## Claim Posture Model

| Posture | Meaning | External Output? |
|---|---|---|
| `full_claim` | Strong evidence + no contradictions | Yes |
| `bounded` | Acceptable evidence + boundary notes required | Yes |
| `no_claim` | Weak evidence or unresolved mechanism | Internal only |
| `internal_only` | Internal claim supported | No external output |
| `blocked` | Evidence too weak or contradictory | No output |

---

## Claim Downgrade Rules

**Rule 1 — Contradiction Downgrades:**
```
contradiction = unresolved → claim_posture -= 1 level
full_claim → bounded
bounded → no_claim
no_claim → blocked
```

**Rule 2 — Missing Evidence Caps:**
```
evidence = insufficient → blocked
evidence = weak → no_claim
```

**Rule 3 — Measurement Maturity Caps:**
```
measurement_maturity = traffic_only → claim_ceiling = bounded
measurement_maturity = not_applicable → blocked or internal_only
```

---

## Claim Boundary Requirements

| Posture | Boundary Notes Required? |
|---|---|
| `full_claim` | Recommended |
| `bounded` | **Required** — must document evidence gaps |
| `no_claim` | **Required** — must document what is missing |
| `internal_only` | **Required** — must document why not external |
| `blocked` | **Required** — must document block reason |

---

## Claim Exposure Sequence

```
1. Evidence sufficiency evaluated → evidence_class
2. Contradiction state checked → contradiction_state
3. Measurement maturity assessed → measurement_maturity
4. Claim ceiling = min(evidence_class, measurement_maturity, entitlement)
5. Claim posture assigned based on ceiling
6. Boundary notes attached if bounded or lower
7. Exposure gate applied based on public_safe_allowed
```

---

## Forbidden Claim Phrases

These phrases are **never permitted** in any output layer:

| Forbidden Phrase | Reason | Safe Replacement |
|---|---|---|
| "Exact ROI" | Measurement rarely supports this precision | "estimated contribution" |
| "Guaranteed lift" | No guarantee in diagnostic claims | "supported improvement direction" |
| "Proven cause" | System does not claim causal attribution | "likely mechanism" |
| "Root cause confirmed" | RCA does not confirm — it proposes | "primary hypothesis" |
| "Exact lift" | Requires controlled experiment | "bounded estimate" |

---

## Exposure Gate Matrix

| public_safe_allowed | claim_posture | output_layer |
|---|---|---|
| true | full_claim | O1_member_safe |
| true | bounded | O1_member_safe |
| false | bounded | O2_review_safe |
| false | no_claim | O2_review_safe |
| false | internal_only | O2_review_safe |
| false | blocked | O3_internal |

---

## Related

- [[04_GOVERNANCE/02_Entitlement_Recovery_Gates]] — Tier-gated recovery
- [[04_GOVERNANCE/03_Secrecy_Classification]] — Secrecy classes
- [[06_OUTPUT/01_Output_Projection]] — Output layer definitions
- [[03_DOMAIN/04_Derived_Diagnostic_Metrics]] — Derived diagnostic metrics reference