---

id: forbidden-drift
title: "04 Forbidden Drift"
type: governance
status: active_supporting
secrecy: INTERNAL
portable: true
external_refs_allowed: false
canonical_owner: false
source_ids:
  - USER-DIR-001
  - USER-DIR-001
related:
  - 04_GOVERNANCE/03_Secrecy_Classification
  - 90_META/08_Unresolved_Items
  - 90_META/00_Source_Inventory
---

# 04 Forbidden Drift — THE ONLY Active File Allowed to Contain Forbidden Terms

> Status: **active_supporting** | Secrecy: INTERNAL
> Critical: This file is the **Sole authoritative source** for forbidden terms in active runtime.

## Purpose

This file is the **Sole canonical source** for forbidden terms. All forbidden terms in active runtime must appear ONLY here, in `90_META/`, or in `99_ARCHIVE/`. No other active file may contain these terms.

---

## Forbidden Terms and Their Replacements

| Forbidden Term | Replacement | Notes |
|---|---|---|
| `family` | `group`, `surface`, `domain` | Ambiguous term — use explicit group/surface/domain |
| `cross_family` | `cross_surface` | Routing constraint term |
| `same_family` | `same_surface` | Routing constraint term |
| `HITL` | `fail_closed_governance` | Explicit governance state replaces human-in-the-loop |
| `human_review` | `requires_additional_evidence` | Structured evidence path replaces human review |
| `requires_human_review` | `evidence_resolution_required` | Structured evidence path |
| `human-in-the-loop` | `structured_entitlement_check` | Entitlement-gated recovery replaces HITL |
| `human_approval` | `governance_condition_pass` | Explicit governance pass state |
| `AI runtime` | `deterministic_runtime` | Avoids conflating infrastructure with diagnostic authority |
| `ML runtime` | `deterministic_runtime` | Same as above |
| `DeepSHAP` | `[not permitted in active runtime]` | Not a permitted active runtime component |
| `autoencoder` | `[not permitted in active runtime]` | Not a permitted active runtime component |
| `neural_network` | `[not permitted in active runtime]` | Not a permitted active runtime component |
| `agentic_AI` | `[not permitted in active runtime]` | Not a permitted active runtime component |
| `LLM_agent` | `[not permitted in active runtime]` | Not a permitted active runtime component |
| `cross-family` | `cross-surface` | Routing constraint term |
| `fabricate` (in mechanism context) | Not permitted | UNRESOLVED must stay UNRESOLVED |
| `exact ROI` | `estimated contribution`, `bounded estimate` | Never claim exact in diagnostic output |
| `guaranteed lift` | `supported improvement direction` | No guarantees in diagnostic claims |
| `proven cause` | `likely mechanism`, `primary hypothesis` | System does not claim causal attribution |
| `root cause confirmed` | `primary hypothesis`, `mechanism proposed` | RCA proposes, does not confirm |
| `exact lift` | `bounded estimate`, `direction of change` | Requires controlled experiment |

---

## Why These Terms Are Forbidden

| Term | Reason Forbidden |
|---|---|
| `family`, `cross_family` | Ambiguous — could mean product group, audience group, surface group. Use explicit term. |
| `HITL`, `human_review`, `human_approval` | Violates deterministic runtime principle — all review paths replaced with explicit fail-closed states |
| `AI runtime`, `ML runtime` | Conflates infrastructure with diagnostic authority — diagnostic authority comes from evidence, not inference |
| `DeepSHAP`, `autoencoder`, `neural_network`, `agentic_AI`, `LLM_agent` | Not permitted in deterministic runtime — archive/reference only |
| `exact ROI`, `exact lift` | Measurement maturity rarely supports this precision; claiming it violates evidence-gating |
| `guaranteed lift` | No guarantees in diagnostic claims — violates no-fabrication rule |
| `proven cause`, `root cause confirmed` | System proposes mechanisms via RCA, does not confirm causation |

---

## Migration Notes

All instances of these terms in active files must be replaced per the replacement table above.

**Forbidden term verification command:**
```
rg -i 'family|surface|human_review|HITL|human-in-the-loop|cross-surface' marsci_brain --type md -l
```
Expected matches: only `04_GOVERNANCE/04_Forbidden_Drift.md`, `90_META/`, and `99_ARCHIVE/` files

---

## Related

- [[04_GOVERNANCE/03_Secrecy_Classification]] — Secrecy classes
- [[90_META/05_Link_Audit]] — Link audit results
- [[90_META/06_Validation_Report]] — Validation metrics
- [[90_META/07_Portability_Report]] — Formal portability certification