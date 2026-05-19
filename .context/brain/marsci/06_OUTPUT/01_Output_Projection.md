---

id: output-projection
title: "01 Output Projection"
type: output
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
  - 06_OUTPUT/02_Public_Safe_Vocabulary
  - 04_GOVERNANCE/01_Claim_Exposure_Gates
---

# 01 Output Projection

> Status: **active_canonical**
> Secrecy: INTERNAL
> Max lines: ~150

---

## Output Layers

| Layer | Output Type | Secrecy | Allowed Content |
|---|---|---|---|
| **O1_member_safe** | Member-facing safe output | MEMBER | Bounded or full claims when evidence supports |
| **O2_review_safe** | Internal-review-safe output | INTERNAL | No public-safe projection; internal claims only |
| **O3_internal** | Internal-only output | PROTECTED | All internal content including blocked states |

---

## Allowed/Forbidden Per Layer

| Content | O1 | O2 | O3 |
|---|---|---|---|
| Diagnostic claim (bounded/full) | YES | NO | NO |
| Recovery playbook | YES (Lite=W3 only) | NO | NO |
| Internal-only guidance | NO | YES | YES |
| Blocked state | NO | NO | YES |
| Exact ROI claims | NO | NO | NO |
| Guaranteed lift claims | NO | NO | NO |
| Forbidden terms | NO | NO | NO |

---

## Projection Rules

```
1. Receive claim_posture and public_safe_allowed from S07
2. Apply vocabulary check (06_OUTPUT/02_Public_Safe_Vocabulary.md)
3. Apply entitlement check (04_GOVERNANCE/02_Entitlement_Recovery_Gates.md)
4. Assign output_layer based on:
   - public_safe_allowed = true + bounded/full claim → O1_member_safe
   - public_safe_allowed = false → O2_review_safe or O3_internal
5. Strip forbidden terms from projected content
6. Apply boundary notes from claim_posture
```

---

## S10 Constraint (CRITICAL)

S10 must NOT:
- Create new diagnostic claims
- Create new recovery logic
- Introduce new mechanisms

S10 may ONLY:
- Repackage S08-authorized output
- Apply vocabulary sanitization
- Map to bundle_exposure_policy

---

## Related

- [[06_OUTPUT/02_Public_Safe_Vocabulary]] — Public-safe vocabulary
- [[04_GOVERNANCE/01_Claim_Exposure_Gates]] — Claim exposure rules