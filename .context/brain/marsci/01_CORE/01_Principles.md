---

id: principles
title: "01 Principles"
type: core
status: active_core
secrecy: INTERNAL
portable: true
external_refs_allowed: false
canonical_owner: false
source_ids:
  - USER-DIR-001
  - USER-DIR-001
  - AFX-BRAIN-SSOT
related:
  - 01_CORE/02_Authority_And_Abstention
  - 01_CORE/03_Agent_Reasoning_Protocol
  - 03_DOMAIN/01_Lanes_KPI_AFX
  - 04_GOVERNANCE/04_Forbidden_Drift
---

# 01 Principles — 7 Core MarSci Principles

> Status: **active_canonical**
> Secrecy: INTERNAL
> Max lines: ~150

---

## P1: MarSci Is a Diagnostic Decision Layer

MarSci is **not a reporting layer**. It transforms KPI movements into diagnostic claims and recovery recommendations.

- Reporting shows what happened
- MarSci explains why and recommends what to do
- KPI movement without diagnosis is noise; diagnosis without evidence is guessing

---

## P2: KPI Is Downstream Observation — Never Root Cause

KPI is a **symptom**, never a cause.

- KPI movement triggers diagnosis but does not explain itself
- Root causes live in lanes: creative, signal, audience, placement, auction, funnel, measurement
- Mechanistic chain: KPI observed → lane identified → mechanism hypothesized → evidence evaluated → claim bounded

---

## P3: Claims Are Bounded by Evidence Sufficiency and Measurement Maturity

No claim may exceed the support that evidence and measurement maturity provide.

| Evidence Level | Measurement Maturity | Max Claim Posture |
|---|---|---|
| weak | any | `blocked` or `no_claim` |
| bounded | partial | `bounded` |
| acceptable | valid | `bounded` or `full_when_supported` |
| strong | valid+ | `full_claim` |

---

## P4: Recovery Is Entitlement-Gated by Member Tier

Recovery windows and action intensity are determined by member tier — not by diagnosis alone.

| Tier | W1 | W2 | W3 | Claim Ceiling |
|---|---|---|---|---|
| Free | No | No | No | no_claim |
| Lite | No | No | Yes (low-intensity only) | bounded |
| Pro | Yes | Yes | Yes | bounded_or_full |
| Govern | Yes | Yes | Yes | full |

---

## P5: Reasoning Follows Stage-Gated Pipeline (S00–S10)

Each stage has a single responsibility and explicit input/output contracts. No stage may claim another stage's territory.

- S03 = lane-only (forbid surface routing — use explicit lane)
- S08A = cross-surface only (forbid cross-domain)
- S10 = output orchestration only (forbid new diagnosis/recovery logic creation)

---

## P6: Validation Is L5 — Downstream of Reasoning

Validation belongs to L5. It is downstream of observation, mapping, and diagnosis.

- L5 **cannot** rewrite observation records
- L5 **cannot** mutate layer contracts
- L5 **cannot** treat post-hoc narrative as proof
- L5 **governs durable learning** — only validated outcomes shape permanent knowledge

**Closure Rule:** A case is not closed until L5 assigns explicit validation status. Silence is not a valid state.

---

## P7: The Brain Is Portable — No Guessing, No External References

- All links are local Obsidian wikilinks
- Missing content must be marked `missing_source` or `unresolved` in `90_META/08_Unresolved_Items.md`
- Forbidden terms (`surface`, `fail_closed_governance`, `deterministic_runtime`, etc.) belong only in `[[04_GOVERNANCE/04_Forbidden_Drift]]`, `[[90_META/]]`, or `[[99_ARCHIVE/]]`
- No secrets or credentials in any active file

---

## Related

- [[01_CORE/02_Authority_And_Abstention]] — Authority hierarchy and abstention rules
- [[01_CORE/03_Agent_Reasoning_Protocol]] — Diagnostic reasoning order
- [[03_DOMAIN/01_Lanes_KPI_AFX]] — Lanes and AFX definition