---

id: entitlement-recovery-gates
title: "02 Entitlement Recovery Gates"
type: governance
status: active_core
secrecy: INTERNAL
portable: true
external_refs_allowed: false
canonical_owner: false
source_ids:
  - USER-DIR-001
  - USER-DIR-001
  - AFX-RECOVERY-ENTITLEMENT
  - AFX-RECOVERY-WINDOW
related:
  - 04_GOVERNANCE/01_Claim_Exposure_Gates
  - 04_GOVERNANCE/03_Secrecy_Classification
---

# 02 Entitlement and Recovery Gates

> Status: **active_canonical**
> Secrecy: INTERNAL
> Max lines: ~200

---

## Member Tier Definition

| Tier | Recovery Access | Claim Ceiling | Output Layer |
|---|---|---|---|
| **Free** | No recovery windows | `no_claim` | No external output |
| **Lite** | W3 only (low-intensity only) | `bounded` | O1_member_safe when evidence passes |
| **Pro** | W1, W2, W3 (when evidence supports) | `bounded_or_full_when_supported` | O1_member_safe |
| **Govern** | W1, W2, W3 (full governed) | `full_when_supported_else_bounded` | O1_member_safe |

---

## Recovery Windows

| Window | Code | Purpose | Lite | Pro | Govern |
|---|---|---|---|---|---|
| 24h Stabilize | W1_24h_stabilize | Stop immediate deterioration | No | Yes | Yes |
| 7–14d Repair/Optimize | W2_7_14d_repair_optimize | Repair diagnosed intent | No | Yes | Yes |
| 30d Structural Fix | W3_30d_structural_fix | Structural repair | Yes (low only) | Yes | Yes |

---

## Lite Tier Rules

**CRITICAL — Lite may ONLY access W3 at low_intensity_only.**

| Lite Request | Outcome |
|---|---|
| W1 requested | `entitlement_locked` — emit upgrade guidance |
| W2 requested | `entitlement_locked` — emit upgrade guidance |
| W3 requested | Allow with `low_intensity_only`; apply Lite output template |

---

## Lite Output Template (W3 only — 7 required sections)

```
1. what_changed — Observed diagnostic change, bounded language
2. likely_diagnostic_center — Mechanism hypothesis; not proven cause
3. why_this_is_bounded — Explicit evidence limitation explanation
4. 30d_structural_fix_direction — Structural repair direction; no urgent framing
5. what_to_inspect_first — Inspection priority; observational only
6. what_not_to_change_yet — Explicit list of not-yet-warranted actions
7. validation_needed — What evidence would support a stronger claim
```

**Required boundary note:**
> "Lite includes low-intensity structural recovery guidance only. Urgent stabilization and active optimization workflows are not included."

---

## Pro / Govern Output Template (W1/W2/W3)

| Tier | Intensity | Claim Ceiling | Additional Sections |
|---|---|---|---|
| Pro | medium_to_high_when_evidence_supports | bounded_or_full_when_supported | 7 core sections |
| Govern | full_governed | full_when_supported_else_bounded | 7 core + audit_trail + claim_boundary_pack |

---

## Recovery Entitlement Check

```
1. Receive member_tier from upstream
2. Check tier against recovery_tier_entitlement.yaml
3. If entitlement blocked for requested window → emit entitlement_locked
4. Check data_readiness (freshness, measurement validity)
5. Check evidence_sufficiency_state
6. If evidence insufficient → emit inspect_first; do NOT emit recovery playbook
7. Check contradiction_state — unresolved → downgrade or block
8. Assign recovery_intensity based on tier and evidence
9. Emit recovery_output OR fail_closed_state
```

---

## Fail-Closed States

| State | Trigger | Response |
|---|---|---|
| `entitlement_locked` | Tier does not permit window | Block; emit upgrade guidance |
| `evidence_insufficient` | Evidence not available | inspect_first; no playbook |
| `contradiction_unresolved` | Unresolved contradictions | recovery_bounded or blocked |
| `measurement_maturity_caps_claim` | Measurement below threshold | Cap claim ceiling |
| `no_recovery_needed` | No recovery need detected | no_recovery_needed |

---

## S10 Constraint (CRITICAL)

**S08 emits `s10_constraint_enforced: true` in every quality stamp.**

S10 must NOT:
- Create new recovery logic
- Introduce new diagnostic claims
- Repackage unauthorized recovery output

S10 may ONLY repackage S08-authorized recovery output.

---

## Related

- [[04_GOVERNANCE/01_Claim_Exposure_Gates]] — Claim posture rules
- [[04_GOVERNANCE/03_Secrecy_Classification]] — Secrecy classes
- [[06_OUTPUT/01_Output_Projection]] — Output layers