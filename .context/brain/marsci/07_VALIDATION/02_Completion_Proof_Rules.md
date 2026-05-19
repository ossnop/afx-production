---

id: completion-proof-rules
title: "02 Completion Proof Rules"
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
related:
  - 07_VALIDATION/01_Validation_Gates
  - 07_VALIDATION/03_Decision_Simulation_Tests
---

# 02 Completion Proof Rules

> Status: **active_canonical**
> Secrecy: INTERNAL
> Max lines: ~150

---

## Docs-Ready ≠ Implementation-Ready

Having documentation does not mean implementation is complete.

| Documentation | Implementation? |
|---|---|
| Stage spec exists | Stage implemented correctly |
| Contract defined | Contract enforced |
| Governance policy written | Policy enforced |
| Vocabulary list exists | Vocabulary check working |

**Rule:** Documentation establishes intent; proof establishes reality.

---

## No Runtime Claims Without Proof

| Claim | Proof Required |
|---|---|
| "S08 emits s10_constraint_enforced" | Test simulation: S10 never creates new recovery logic |
| "Lite may only access W3" | Test simulation: W1/W2 requests return entitlement_locked |
| "No exact ROI claims" | Test simulation: vocabulary check catches and replaces exact ROI |
| "Contradiction downgrades claim" | Test simulation: unresolved contradiction produces downgraded claim |
| "Validation at L5" | Test simulation: no diagnostic claim in L1-L4 claims validation authority |

---

## Proof Categories

| Category | Description | Example |
|---|---|---|
| **Stage proof** | Stage emits correct output contract | S03 emits primary_lane + lane_confidence |
| **Gate proof** | Gate correctly blocks/passes | entitlement_locked when Lite requests W1 |
| **Vocabulary proof** | Forbidden phrases caught and replaced | "exact ROI" → "estimated contribution" |
| **Abstention proof** | UNRESOLVED produces inspect-first not fabrication | S05 with no match → no_claim + inspect-first |
| **Separation proof** | No layer claims another layer's territory | S10 does not create new diagnosis |

---

## Simulation Test Requirement

All proof categories must be verified through simulation tests (see `07_VALIDATION/03_Decision_Simulation_Tests.md`).

---

## Related

- [[07_VALIDATION/01_Validation_Gates]] — Validation gate model
- [[07_VALIDATION/03_Decision_Simulation_Tests]] — Simulation tests