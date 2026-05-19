---

id: validation-gates
title: "01 Validation Gates"
type: validation
status: active_core
secrecy: INTERNAL
portable: true
external_refs_allowed: false
canonical_owner: false
source_ids:
  - USER-DIR-001
  - USER-DIR-001
  - AFX-VALIDATION-POSITIONING
  - AFX-READINESS-GATE
related:
  - 07_VALIDATION/02_Completion_Proof_Rules
  - 07_VALIDATION/03_Decision_Simulation_Tests
---

# 01 Validation Gates

> Status: **active_canonical**
> Secrecy: INTERNAL
> Max lines: ~150

---

## Validation Gate Model

Validation gates attach at **L5** — downstream of reasoning and diagnosis.

```
Observation → Domain Mapping → Diagnostic Reasoning → Explanation → L5 Validation
                                                         (NOT part of L5)    (L5 VALIDATES)
```

---

## Gate Types

| Gate | When Applied | Pass Condition |
|---|---|---|
| **Evidence Gate** | S05 RCA complete | Evidence sufficiency >= acceptable |
| **Claim Readiness Gate** | S07 before output | claim_posture assigned with boundary notes |
| **Entitlement Gate** | S08 before recovery | member_tier permits requested window |
| **Measurement Maturity Gate** | S07 claim ceiling | measurement_maturity >= required level |
| **Contradiction Gate** | S05 after RCA | contradiction_state != material |
| **Public Safety Gate** | S10 before projection | no forbidden phrases; vocabulary check pass |

---

## Validation Status Classes

| Status | Meaning |
|---|---|
| **Confirmed** | Validation evidence materially supports diagnosis |
| **Partially Confirmed** | Some evidence supports; gaps remain |
| **Rejected** | Validation evidence contradicts diagnosis |
| **Unresolved** | Evidence insufficient or mixed |
| **Not Yet Tested** | No validation action executed |

---

## L5 Validation Rules

L5 **can:**
- Classify validation status
- Recommend recalibration
- Trigger update requests
- Preserve evidence trail
- Close or reopen learning loops

L5 **cannot:**
- Rewrite original observation record
- Silently replace domain knowledge
- Treat post-hoc narrative as proof
- Alter Brain layer definitions

---

## Closure Rule

A case is not architecturally closed until L5 assigns **one explicit validation status**.

Silence is not a valid validation state. Either `Unresolved` or `Not Yet Tested` must be assigned.

---

## Related

- [[07_VALIDATION/02_Completion_Proof_Rules]] — Completion proof rules
- [[07_VALIDATION/03_Decision_Simulation_Tests]] — Simulation tests