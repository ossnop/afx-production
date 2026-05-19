---

id: diagnostic-router
title: "03 Diagnostic Router"
type: engine
status: active_supporting
secrecy: INTERNAL
portable: true
external_refs_allowed: false
canonical_owner: false
source_ids:
  - USER-DIR-001
  - USER-DIR-001
  - AFX-BRAIN-SSOT
  - AFX-S03
  - AFX-S04
related:
  - 02_ENGINE/01_Runtime_Stages
  - 03_DOMAIN/01_Lanes_KPI_AFX
---

# 03 Diagnostic Router

> Status: **active_canonical**
> Secrecy: INTERNAL
> Max lines: ~150

---

## Routing Logic Overview

The diagnostic router maps KPI signals through the stage pipeline:

```
KPI Signal → S01 validation → S02 KPI construction → S03 lane resolution
→ S04 signature resolution → S05 RCA → S07 claim readiness → S08 recovery direction
→ S10 output projection
```

---

## S03 Routing Rules

| Signal Pattern | Primary Lane | Confidence Threshold |
|---|---|---|
| CTR, CPC, Frequency movement | creative | 0.6 |
| Reach, impressions, audience overlap shift | audience | 0.6 |
| CTR, CVR by placement | placement | 0.6 |
| CPC, CPM, CPA movement | auction | 0.6 |
| CVR, ATC, IC movement by stage | funnel | 0.6 |
| Signal density, event gap | measurement | 0.6 |

**Routing Rule:** When confidence < threshold, emit `review_required` and flag alternative lanes for S04 consideration.

---

## S04 Signature Routing

Signature routing is governed by the RCA registry lookup:

```
selected_anchor + selected_behavior → mechanism_id (or UNRESOLVED)
```

**UNRESOLVED path:**
1. mechanism_result = UNRESOLVED
2. fix_playbook_result = UNRESOLVED
3. rca_state = no_claim | review_required
4. Emit `inspect_first` guidance
5. Do NOT fabricate mechanism

---

## S08A Cross-Surface Routing

| Surface Type | Routing Constraint |
|---|---|
| paid_media | paid_media diagnostics only |
| owned_earned | owned_earned diagnostics only |
| brand_commerce_crm | brand_commerce_crm diagnostics only |
| marketplace_commerce | marketplace_commerce diagnostics only |

**FORBID:** Routing diagnostics across surface types at S08A without explicit reconciliation.

---

## Output Layer Routing

| Claim Posture | public_safe_allowed | Output Layer |
|---|---|---|
| full_claim | true | O1_member_safe |
| bounded | true | O1_member_safe |
| no_claim | false | O2_review_safe |
| internal_only | false | O2_review_safe |
| blocked | false | O3_internal |

---

## Abstention Routing

When `rca_state = no_claim | blocked`:
1. Do not emit recovery playbook
2. Emit `inspect_first` guidance
3. Set `output_layer = O2_review_safe` or `O3_internal`
4. Add explicit reason and conditions for lifting abstention

---

## Related

- [[02_ENGINE/01_Runtime_Stages]] — Stage model
- [[03_DOMAIN/01_Lanes_KPI_AFX]] — Lane definitions and AFX model