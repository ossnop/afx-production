---

id: secrecy-classification
title: "03 Secrecy Classification"
type: governance
status: active_core
secrecy: INTERNAL
portable: true
external_refs_allowed: false
canonical_owner: false
source_ids:
  - USER-DIR-001
  - USER-DIR-001
related:
  - 04_GOVERNANCE/01_Claim_Exposure_Gates
  - 04_GOVERNANCE/04_Forbidden_Drift
  - 06_OUTPUT/06_OUTPUT/01_Output_Projection
---

# 03 Secrecy Classification

> Status: **active_canonical**
> Secrecy: INTERNAL
> Max lines: ~150

---

## Secrecy Classes

| Class | Exposure | Where Used |
|---|---|---|
| **PUBLIC** | Anyone | Public-facing output |
| **MEMBER** | Logged-in members | O1_member_safe output |
| **ADMIN** | Admin users only | Internal admin tools |
| **INTERNAL** | Internal operators | O2_review_safe output |
| **PROTECTED** | Specific authorized roles | Sensitive internal data |
| **SECRET** | System-only | Never in markdown |

---

## Folder Default Secrecy

| Folder | Default Class | Override Allowed? |
|---|---|---|
| 01_CORE/ | INTERNAL | No |
| 02_ENGINE/ | INTERNAL | No |
| 03_DOMAIN/ | INTERNAL | No |
| 04_GOVERNANCE/ | INTERNAL | No |
| 05_PLATFORM/ | INTERNAL | No |
| 06_OUTPUT/ | Varies by file | See output layer |
| 07_VALIDATION/ | INTERNAL | No |
| 90_META/ | INTERNAL | No |
| 99_ARCHIVE/ | MEMBER | No |

---

## Forbidden Rules by Secrecy

**PUBLIC files must NOT contain:**
- Internal threshold values
- Exact ROI claims
- Guaranteed lift language
- Proprietary mechanism details
- Entitlement tier specifics

**INTERNAL/MEMBER files must NOT contain:**
- Runtime secrets or credentials
- Internal system path references
- `.context/` or `../` paths
- GitHub URLs

---

## Exposure Policy Mapping

| Output Layer | Secrecy | Allowed in Public? |
|---|---|---|
| O1_member_safe | MEMBER | No — member-facing only |
| O2_review_safe | INTERNAL | No — internal review only |
| O3_internal | PROTECTED | No — system internal only |

---

## Related

- [[04_GOVERNANCE/01_Claim_Exposure_Gates]] — Claim exposure rules
- [[04_GOVERNANCE/04_Forbidden_Drift]] — Forbidden terms
- [[06_OUTPUT/01_Output_Projection]] — Output layers
- [[05_PLATFORM/06_Admin_UI_Operations]] — Admin UI operations (ADMIN secrecy)