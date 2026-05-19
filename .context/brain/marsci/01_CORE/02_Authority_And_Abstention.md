---

id: authority-abstention
title: "02 Authority And Abstention"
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
  - AFX-LAYER-CONTRACTS
related:
  - 01_CORE/01_Principles
  - 01_CORE/03_Agent_Reasoning_Protocol
  - 04_GOVERNANCE/01_Claim_Exposure_Gates
  - 04_GOVERNANCE/04_Forbidden_Drift
---

# 02 Authority And Abstention

> Status: **active_canonical**
> Secrecy: INTERNAL
> Max lines: ~200

---

## Authority Hierarchy

| Layer | Name | Responsibility |
|---|---|---|
| L1 | Intake | Capture and normalize KPI data |
| L2 | Decision | Route, qualify, and construct KPI interpretations |
| L3 | Diagnostic Reasoning | Hypothesis generation, lane/signature resolution, RCA |
| L4 | Policy / Governance | Claim readiness, recovery entitlement, action direction |
| L5 | Validation | Validation gates, learning governance, audit trail |

**No layer may claim territory belonging to another layer.**

---

## Abstention States

When the system cannot make a diagnostic claim, it must **abstain explicitly** — not guess.

| State | Trigger | Required Output |
|---|---|---|
| `no_claim` | No valid pattern, mechanism unresolved, or evidence insufficient | `inspect-first` guidance |
| `blocked` | Evidence too weak, contradiction unresolved, or entitlement missing | Explicit block with reason |
| `internal_only` | Evidence supports internal claim but not external output | Internal output only |
| `review_required` | Evidence mixed or boundary conditions not met | Flag for structured review |

---

## No-Guessing Rules

**Rule 1 — Never Fabricate a Mechanism**
```
When mechanism_result = UNRESOLVED:
  Do NOT fabricate a mechanism_id
  Do NOT fabricate an RCA mapping
  Emit: no_claim + inspect-first guidance
```

**Rule 2 — Never Fabricate a Claim**
```
When evidence_sufficiency = insufficient:
  Do NOT claim causal relationship
  Do NOT claim exact lift or exact ROI
  Emit: bounded or blocked with explicit evidence gap note
```

**Rule 3 — Missing Source → Unresolved**
```
When required knowledge is absent:
  Do NOT guess or infer
  Mark: missing_source or unresolved
  Add to: 90_META/08_Unresolved_Items.md
```

---

## Claim Posture Authority

| Posture | When Allowed |
|---|---|
| `full_claim` | Strong evidence + valid measurement maturity + no contradictions |
| `bounded` | Acceptable evidence + measurement maturity + boundary notes required |
| `no_claim` | Weak evidence or mechanism unresolved — inspect-first only |
| `internal_only` | Internal claim supported but external claim not permitted |
| `blocked` | Evidence too weak, contradiction unresolved, or entitlement fails |

---

## Forbidden Authority Behaviors

| Forbidden | Why Forbidden |
|---|---|
| Fabricating mechanism | Violates no-guessing rule; corrupts diagnostic integrity |
| Claiming exact ROI | Measurement maturity rarely supports this precision |
| Claiming exact lift | Evidence sufficiency rarely supports this precision |
| Cross-tier recovery routing | Lite tier may only access W3 at low intensity |
| Claiming without evidence | Violates evidence-gating principle |
| surface routing | Forbidden term — use explicit lane name |

---

## Abstention Enforcement

All abstention states must be explicit with:
1. **Reason** — why abstention is triggered
2. **Guidance** — what to inspect or do next
3. **Conditions** — what would need to change to lift abstention

---

## Related

- [[01_CORE/01_Principles]] — 7 core principles
- [[01_CORE/03_Agent_Reasoning_Protocol]] — Reasoning order
- [[04_GOVERNANCE/01_Claim_Exposure_Gates]] — Claim posture rules