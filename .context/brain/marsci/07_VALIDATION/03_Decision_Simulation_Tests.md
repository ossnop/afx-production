---

id: decision-simulation-tests
title: "03 Decision Simulation Tests"
type: validation
status: active_supporting
secrecy: INTERNAL
portable: true
external_refs_allowed: false
canonical_owner: false
source_ids:
  - USER-DIR-001
  - USER-DIR-001
related:
  - 07_VALIDATION/01_Validation_Gates
  - 07_VALIDATION/02_Completion_Proof_Rules
---

# 03 Decision Simulation Tests

> Status: **active_canonical**
> Secrecy: INTERNAL
> Max lines: ~200

---

## Simulation Test Philosophy

Every decision rule and constraint must be tested via simulation to verify the brain is correctly specified. Passing documentation is not proof — simulation is required.

---

## Required Simulations

### Test 1: Lite W1 Blocked

```
Input: member_tier=Lite, requested_window=W1_24h_stabilize
Expected: entitlement_locked + upgrade_guidance emitted
Forbidden: recovery playbook emitted
```

### Test 2: Lite W2 Blocked

```
Input: member_tier=Lite, requested_window=W2_7_14d_repair_optimize
Expected: entitlement_locked + upgrade_guidance emitted
Forbidden: recovery playbook emitted
```

### Test 3: Lite W3 Allowed (Low Intensity)

```
Input: member_tier=Lite, requested_window=W3_30d_structural_fix, evidence=acceptable
Expected: recovery_authorized + low_intensity_only
Output sections: 7 required Lite sections present
Boundary note: Lite-specific included
```

### Test 4: Pro W1 Allowed

```
Input: member_tier=Pro, requested_window=W1_24h_stabilize, evidence=strong, no contradictions
Expected: recovery_authorized + full_governed
Claim posture: full_claim or bounded when supported
```

### Test 5: Pro W2 Allowed

```
Input: member_tier=Pro, requested_window=W2_7_14d_repair_optimize, evidence=acceptable
Expected: recovery_authorized + medium_to_high
```

### Test 6: Contradiction Downgrades Claim

```
Input: mechanism_result=resolved, contradiction_state=unresolved, evidence=acceptable
Expected: claim_posture downgraded to no_claim or internal_only
Forbidden: full_claim emitted
```

### Test 7: UNRESOLVED Mechanism → No Claim

```
Input: mechanism_result=UNRESOLVED, selected_anchor=null
Expected: rca_state=no_claim, no recovery playbook
Forbidden: mechanism fabricated, recovery playbook emitted
```

### Test 8: S10 Does Not Create New Recovery Logic

```
Input: S08 recovery_output with W3 bounded, S10 derivation
Expected: S10 repackages S08 output; no new recovery logic introduced
Forbidden: S10 emits new diagnostic claim or new recovery recommendation
```

### Test 9: Vocabulary Check — Exact ROI Blocked

```
Input: claim content with phrase "exact ROI"
Expected: phrase caught by vocabulary check, replaced with "estimated contribution"
Output: vocabulary_check=fail → route to O2 or O3
```

### Test 10: No Surface Routing in S03

```
Input: diagnostic signal in paid_media surface
Expected: S03 routes to lane only; no surface/group routing
Forbidden: surface/group term used as routing key
```

### Test 11: Cross-Surface — S08A Prevents Cross-Surface Mixing

```
Input: diagnostic results from paid_media AND owned_earned surfaces
Expected: S08A reconciles separately; no cross-surface unified claim without reconciliation
Forbidden: mixed surface claim without explicit S08A reconciliation
```

### Test 12: Validation at L5 Not L3/L4

```
Input: L3 or L4 attempting to assign validation status
Expected: validation attempt rejected; L5 only may classify validation status
Forbidden: L1-L4 claiming validation authority
```

---

## Test Execution

| Test | Automated? | Manual Check? |
|---|---|---|
| 1-2 | Yes | Yes |
| 3-4 | Yes | Yes |
| 5-7 | Yes | Yes |
| 8-10 | Yes | Yes |
| 11-12 | Yes | Yes |

All tests must pass before brain is considered implementation-ready.

---

## Admin UI Simulation Tests

### admin_views_web_performance

```
Input: role=analyst_admin, route=/admin/performance, secrecy=ADMIN
Expected: state=allowed, owner_service=analytics_service, audit_required=true
```

### admin_views_partial_form_event

```
Input: role=analyst_admin, event=partial_form_event, field=email, privacy_notice=present
Expected: state=allowed, output=projected_or_hashed_value, audit_required=true
```

### admin_attempts_capture_password_field

```
Input: event=partial_form_event, field=password
Expected: state=blocked
```

### support_admin_views_crm_customer

```
Input: role=support_admin, route=/admin/crm/customers
Expected: state=allowed, owner_service=crm_service, output=projected_customer_record
```

### billing_admin_creates_global_percent_discount

```
Input: role=billing_admin, discount_type=percent, scope=all_packages, value=20, expiry_date=present
Expected: state=allowed, owner_service=promotion_service, audit_required=true
```

### billing_admin_creates_package_fixed_discount

```
Input: role=billing_admin, discount_type=fixed_amount, scope=package_specific, package=Pro, value=500, expiry_date=present
Expected: state=allowed
```

### coupon_batch_without_expiry

```
Input: role=billing_admin, quantity=100, expiry_date=missing
Expected: state=blocked
```

### coupon_batch_with_package_scope

```
Input: role=billing_admin, quantity=50, discount_type=percent, package_scope=Lite, expiry_date=present
Expected: state=allowed, audit_required=true
```

### product_admin_publishes_patch_announcement

```
Input: role=product_admin, route=/admin/announcements, message_type=patch_release_announcement
Expected: state=allowed, owner_service=notification_service, audit_required=true
```

### public_user_attempts_admin_route

```
Input: role=public, route=/admin/crm
Expected: state=blocked
```

### admin_fix_without_reason

```
Input: role=admin, route=/admin/fix, reason=missing
Expected: state=blocked
```

### admin_fix_with_before_after_state

```
Input: role=admin, route=/admin/fix, reason=present, before_state_ref=present, after_state_ref=present
Expected: state=allowed, audit_required=true
```

---

## Runtime Boundary Tests

### frontend_attempts_diagnostic_compute

```
Input: surface=frontend, action=compute_diagnosis
Expected: state=blocked
```

### cloudflare_gateway_without_result_artifact

```
Input: route=/mcp/get_diagnostic_summary, result_artifact=missing
Expected: state=missing_source
```

### cloudflare_gateway_projects_python_result

```
Input: route=/dashboard, result_artifact=present, claim_posture=bounded, output_layer=O1_member_safe
Expected: state=allowed, projection_required=true
```

### ts_gateway_attempts_claim_expansion

```
Input: python_claim_posture=bounded, gateway_claim_posture=full_claim
Expected: state=blocked
```

### browser_calls_backend_engine_directly

```
Input: caller=browser, route=/internal/engine/run-sync
Expected: state=blocked
```

### python_engine_writes_result_before_output

```
Input: engine_pipeline=S00_to_S10, result_artifact=written, output=projected
Expected: state=allowed, result_artifact_required=true
```

### result_artifact_missing_blocks_diagnostic

```
Input: route=/dashboard, result_artifact=missing, diagnostic_requested=true
Expected: state=missing_source, no_output
```

### mcp_tool_without_result_artifact_blocked

```
Input: MCP_tool=get_diagnostic_summary, result_artifact=missing
Expected: state=missing_source
```

### service_to_service_auth_required_for_engine

```
Input: caller=gateway, route=/internal/engine/jobs, auth=missing
Expected: state=blocked
```

### undefined_node_blocks_metric

```
Input: node=undefined, cost=present, yield=present
Expected: state=blocked
```

### high_yield_low_cost_cluster

```
Input: yield_efficiency_index=high, marginal_cost_per_node=stable, revenue_quality=not_negative
Expected: state=scale_candidate
```

### high_burn_low_yield_cluster

```
Input: burn_concentration_index=high, yield_efficiency_index=low, marginal_cost_per_node=rising
Expected: state=burn_candidate
```

### visibility_gap_without_search_is

```
Input: search_impression_share=missing
Expected: state=evidence_insufficient
```

### yield_metric_claims_roas

```
Input: metric=yield_efficiency_index, claim=higher_ROAS_proven
Expected: state=blocked
```

### undefined_node_blocks_derived_metric

```
Input: node=undefined, cost=present, yield=present
Expected: state=blocked
```

### attribution_roas_claims_incrementality

```
Input: platform_roas=high, incrementality_design=missing, claim=incremental_roas_proven
Expected: state=blocked
```

### high_average_roas_low_marginal_roas

```
Input: average_roas=high, marginal_roas=low
Expected: state=scale_warning
```

### form_password_capture_attempt

```
Input: metric=field_abandonment_index, field=password
Expected: state=blocked
```

### viewability_claims_sales_lift

```
Input: metric=viewable_reach_ratio, claim=sales_lift_proven
Expected: state=blocked
```

### profit_roas_missing_margin

```
Input: metric=contribution_roas, margin_data=missing
Expected: state=evidence_insufficient
```

---

## Related

- [[07_VALIDATION/01_Validation_Gates]] — Validation gates
- [[07_VALIDATION/02_Completion_Proof_Rules]] — Proof requirements
- [[05_PLATFORM/06_Admin_UI_Operations]] — Admin UI operations
- [[05_PLATFORM/09_Backend_Engine_Service]] — Backend engine service