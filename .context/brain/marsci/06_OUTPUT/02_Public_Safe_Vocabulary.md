---

id: public-safe-vocabulary
title: "02 Public Safe Vocabulary"
type: output
status: active_supporting
secrecy: PUBLIC
portable: true
external_refs_allowed: false
canonical_owner: false
source_ids:
  - USER-DIR-001
  - USER-DIR-001
related:
  - 06_OUTPUT/01_Output_Projection
  - 04_GOVERNANCE/04_Forbidden_Drift
---

# 02 Public Safe Vocabulary

> Status: **active_canonical**
> Secrecy: INTERNAL
> Max lines: ~150

---

## Public-Safe Vocabulary

| Instead of... | Use... | Reason |
|---|---|---|
| "Exact ROI" | "estimated contribution" | Measurement rarely supports exact |
| "Guaranteed lift" | "supported improvement direction" | No guarantees in diagnostic claims |
| "Proven cause" | "likely mechanism" | System proposes, does not prove |
| "Root cause confirmed" | "primary hypothesis" | RCA proposes, does not confirm |
| "Exact lift" | "bounded estimate" | Requires controlled experiment |
| "Proven" | "supported by evidence" | Evidence-based language only |
| "Guaranteed" | "expected when evidence holds" | Probabilistic language only |
| "Significant" | "meaningful within measurement bounds" | Statistical significance not claimed |
| "Proven correlation" | "observed co-movement" | Correlation is observable, not provable |

---

## Forbidden Claim Phrases

These phrases are **never permitted** in O1_member_safe output:

| Forbidden Phrase | Replacement |
|---|---|
| "exact ROI" | "estimated contribution" |
| "guaranteed lift" | "supported improvement direction" |
| "proven cause" | "likely mechanism" |
| "root cause confirmed" | "primary hypothesis" |
| "exact lift" | "bounded estimate" |
| "guaranteed recovery" | "expected recovery when evidence holds" |
| "definitive diagnosis" | "diagnostic assessment" |

---

## Safe Claim Language

| Context | Safe Language |
|---|---|
| Strong evidence + valid measurement | "The evidence supports a bounded claim that..." |
| Acceptable evidence | "The evidence suggests a likely mechanism of..." |
| Weak evidence | "Evidence is insufficient for a claim; inspect-first guidance..." |
| Lite tier W3 | "Bounded structural fix direction: ..." |
| Pro tier | "Recovery recommended with evidence-bounded claim..." |

---

## Vocabulary Check in S10

S10 must run vocabulary check before projecting:
1. Scan projected content for forbidden phrases
2. Replace with safe language per table above
3. If replacement not possible → route to O2_review_safe or O3_internal
4. Log vocabulary_check result in quality stamp

---

## Related

- [[06_OUTPUT/01_Output_Projection]] — Output layer rules
- [[04_GOVERNANCE/04_Forbidden_Drift]] — Forbidden terms