---

id: decision-coverage-map
title: "09 Decision Coverage Map"
type: meta
status: active_supporting
secrecy: INTERNAL
portable: true
external_refs_allowed: false
canonical_owner: false
source_ids:
  - USER-DIR-001
  - USER-DIR-001
related:
  - 90_META/00_Source_Inventory
  - 90_META/08_Unresolved_Items
---

# 09 Decision Coverage Map

> Status: **active_canonical**
> Secrecy: INTERNAL
> Purpose: Map all canonical decisions to their owner files, inputs, outputs, and abstention states.

---

## Decision Questions

All 20+ decision questions that the brain must answer, mapped to canonical owners.

---

| # | Decision Question | Canonical Owner | Input | Output | Abstention State |
|---|---|---|---|---|---|
| 1 | Is KPI movement diagnostic or noise? | 02_ENGINE/03_Diagnostic_Router | kpi_signals[] | qualified_signal or noise_rejected | noise_rejected |
| 2 | Which lane does KPI signal map to? | 03_DOMAIN/01_Lanes_KPI_AFX | kpi_signals[], lane_indicators | primary_lane, lane_confidence | review_required |
| 3 | Is lane confidence above threshold? | 02_ENGINE/03_Diagnostic_Router | lane_confidence | proceed or review_required | review_required |
| 4 | Does signature match a known pattern? | 02_ENGINE/01_Runtime_Stages (S04) | primary_lane, kpi_signals[] | winning_pattern_id or UNRESOLVED | UNRESOLVED |
| 5 | Is mechanism resolvable? | 02_ENGINE/01_Runtime_Stages (S05) | selected_anchor, selected_behavior | mechanism_result: resolved or UNRESOLVED | UNRESOLVED |
| 6 | What is the claim posture ceiling? | 04_GOVERNANCE/01_Claim_Exposure_Gates | evidence_class, measurement_maturity | claim_posture | no_claim |
| 7 | Does contradiction exist and is it material? | 03_DOMAIN/02_Evidence_Uncertainty_Contradiction | evidence_state, contradiction_check | resolved, unresolved, material | material → block |
| 8 | Does evidence support a recovery recommendation? | 04_GOVERNANCE/02_Entitlement_Recovery_Gates | evidence_sufficiency_state, claim_posture | recovery_authorized or fail_closed | fail_closed |
| 9 | Does member tier permit the requested window? | 04_GOVERNANCE/02_Entitlement_Recovery_Gates | member_tier, requested_window | authorized_windows[] or entitlement_locked | entitlement_locked |
| 10 | Is Lite tier requesting W1 or W2? | 04_GOVERNANCE/02_Entitlement_Recovery_Gates | member_tier, requested_window | entitlement_locked + upgrade_guidance | N/A |
| 11 | Is Lite W3 request at low intensity only? | 04_GOVERNANCE/02_Entitlement_Recovery_Gates | member_tier, requested_window=W3 | low_intensity_only + Lite template | N/A |
| 12 | Is cross-surface reconciliation required? | 02_ENGINE/01_Runtime_Stages (S08A) | diagnostic_results[], surface_ids | reconciliation_status | no_signal |
| 13 | Is S10 attempting to create new recovery logic? | 04_GOVERNANCE/02_Entitlement_Recovery_Gates | S10 derivation_path | violation flagged or pass | N/A |
| 14 | Is output vocabulary safe for public projection? | 06_OUTPUT/02_Public_Safe_Vocabulary | projected_content | vocabulary_check: pass or fail | fail → O2/O3 |
| 15 | Is claim posture at or below entitlement ceiling? | 04_GOVERNANCE/01_Claim_Exposure_Gates | claim_posture, entitlement_ceiling | claim_ceiling | blocked |
| 16 | Is evidence sufficiency at required level? | 03_DOMAIN/02_Evidence_Uncertainty_Contradiction | evidence_class | proceed or no_claim | insufficient → blocked |
| 17 | Is measurement maturity sufficient for claim? | 03_DOMAIN/03_Data_Readiness_Outcome_Truth | measurement_maturity | proceed or cap_claim | traffic_only → bounded |
| 18 | Does validation status close the case? | 07_VALIDATION/01_Validation_Gates | validation_status | Confirmed, Rejected, Unresolved, Not Yet Tested | Unresolved |
| 19 | Does a forbidden term appear in active content? | 04_GOVERNANCE/04_Forbidden_Drift | active_content | violation flagged | N/A |
| 20 | Is the file using local wikilinks only? | 00_BOOT | file_content | pass or external_ref_found | N/A |
| 21 | Can admin view web performance? | 05_PLATFORM/06_Admin_UI_Operations | admin_role, route, secrecy | allowed/blocked | blocked | covered |
| 22 | Can admin track source journey? | 05_PLATFORM/06_Admin_UI_Operations | source, session, route | journey_path/projected_event | blocked | covered |
| 23 | Can admin view partial form events? | 05_PLATFORM/06_Admin_UI_Operations | form_event, privacy_policy | projected_partial_event | blocked | covered |
| 24 | Can admin view revenue linkage? | 05_PLATFORM/06_Admin_UI_Operations | revenue_event, package, source | revenue_link_context | blocked | covered |
| 25 | Can admin inspect CRM? | 05_PLATFORM/06_Admin_UI_Operations | customer_ref, role | projected_customer_record | blocked | covered |
| 26 | Can admin create discount? | 05_PLATFORM/06_Admin_UI_Operations | discount_contract | discount_created | blocked | covered |
| 27 | Can admin batch-generate coupons? | 05_PLATFORM/06_Admin_UI_Operations | coupon_generation_contract | coupon_batch_created | blocked | covered |
| 28 | Can admin send notification? | 05_PLATFORM/06_Admin_UI_Operations | audience, template, preference | notification_queued | blocked | covered |
| 29 | Can admin publish announcement? | 05_PLATFORM/06_Admin_UI_Operations | announcement_contract | announcement_published | blocked | covered |
| 30 | Can admin inspect feedback/contact? | 05_PLATFORM/06_Admin_UI_Operations | feedback_ref, role | projected_feedback | blocked | covered |
| 31 | Can admin initiate fix? | [[05_PLATFORM/06_Admin_UI_Operations]] | fix_contract, reason | fix_started_or_blocked | blocked | covered |
| 32 | Can node yield efficiency index be computed? | [[03_DOMAIN/01_Lanes_KPI_AFX]] | node, yield, cost defined | bounded_metric | blocked | covered |
| 33 | Can marginal cost per node be computed? | [[03_DOMAIN/01_Lanes_KPI_AFX]] | node, yield, cost, stable_window | bounded_metric | blocked | covered |
| 34 | Is visibility gap computable? | [[03_DOMAIN/01_Lanes_KPI_AFX]] | search_impression_share available | bounded_metric | blocked | covered |
| 35 | Is opportunity density computable? | [[03_DOMAIN/01_Lanes_KPI_AFX]] | search_impression_share, active_node_count | bounded_metric | blocked | covered |
| 36 | Is burn concentration index computable? | [[03_DOMAIN/01_Lanes_KPI_AFX]] | cost, node_defined | bounded_metric | blocked | covered |
| 37 | Can cluster be identified as scale_candidate? | [[03_DOMAIN/01_Lanes_KPI_AFX]] | yield_efficiency=high, marginal_cost=stable, visibility_gap=non_blocking | scale_decision | blocked | covered |
| 38 | Can cluster be identified as burn_candidate? | [[03_DOMAIN/01_Lanes_KPI_AFX]] | burn_concentration=high, yield_efficiency=low, marginal_cost=rising | burn_decision | blocked | covered |
| 39 | Can incremental_conversions_per_spend be computed? | [[03_DOMAIN/04_Derived_Diagnostic_Metrics]] | experiment_or_counterfactual, treatment_group, control_group | bounded_metric | blocked | covered |
| 40 | Can incremental_roas be computed? | [[03_DOMAIN/04_Derived_Diagnostic_Metrics]] | incrementality_evidence, revenue, spend | bounded_metric | blocked | covered |
| 41 | Can lift_confidence_band be computed? | [[03_DOMAIN/04_Derived_Diagnostic_Metrics]] | confidence_interval, absolute_lift | bounded_metric | blocked | covered |
| 42 | Can marginal_roas be computed? | [[03_DOMAIN/04_Derived_Diagnostic_Metrics]] | delta_revenue, delta_spend | bounded_metric | blocked | covered |
| 43 | Can marginal_cac be computed? | [[03_DOMAIN/04_Derived_Diagnostic_Metrics]] | delta_spend, delta_customers | bounded_metric | blocked | covered |
| 44 | Can saturation_pressure_index be computed? | [[03_DOMAIN/04_Derived_Diagnostic_Metrics]] | marginal_roas, average_roas | bounded_metric | blocked | covered |
| 45 | Can demand_capture_gap be computed? | [[03_DOMAIN/04_Derived_Diagnostic_Metrics]] | eligible_demand_proxy, captured_demand | bounded_metric | blocked | covered |
| 46 | Can query_coverage_ratio be computed? | [[03_DOMAIN/04_Derived_Diagnostic_Metrics]] | active_query_clusters, eligible_query_clusters | bounded_metric | blocked | covered |
| 47 | Can viewable_reach_ratio be computed? | [[03_DOMAIN/04_Derived_Diagnostic_Metrics]] | viewable_impressions, served_impressions | bounded_metric | blocked | covered |
| 48 | Can attention_adjusted_cpm be computed? | [[03_DOMAIN/04_Derived_Diagnostic_Metrics]] | attention_proxy, viewability_signal | bounded_metric | blocked | covered |
| 49 | Can invalid_traffic_risk_index be computed? | [[03_DOMAIN/04_Derived_Diagnostic_Metrics]] | invalid_impressions, served_impressions | bounded_metric | blocked | covered |
| 50 | Can attention_quality_score be computed? | [[03_DOMAIN/04_Derived_Diagnostic_Metrics]] | viewability, dwell, interaction, scroll_depth | bounded_metric | blocked | covered |
| 51 | Can form_start_to_submit_loss be computed? | [[03_DOMAIN/04_Derived_Diagnostic_Metrics]] | form_start, form_submit | bounded_metric | blocked | covered |
| 52 | Can field_abandonment_index be computed? | [[03_DOMAIN/04_Derived_Diagnostic_Metrics]] | abandonments_at_field, form_starts | bounded_metric | blocked | covered |
| 53 | Can journey_revenue_density be computed? | [[03_DOMAIN/04_Derived_Diagnostic_Metrics]] | revenue, journey_count | bounded_metric | blocked | covered |
| 54 | Can source_to_revenue_lag be computed? | [[03_DOMAIN/04_Derived_Diagnostic_Metrics]] | revenue_event_time, first_source_event_time | bounded_metric | blocked | covered |
| 55 | Can contribution_roas be computed? | [[03_DOMAIN/04_Derived_Diagnostic_Metrics]] | contribution_margin, ad_spend | bounded_metric | blocked | covered |
| 56 | Can payback_period be computed? | [[03_DOMAIN/04_Derived_Diagnostic_Metrics]] | cumulative_margin, acquisition_cost | bounded_metric | blocked | covered |
| 57 | Can ltv_to_cac_ratio be computed? | [[03_DOMAIN/04_Derived_Diagnostic_Metrics]] | ltv_model, customer_acquisition_cost | bounded_metric | blocked | covered |

---

## Abstention State Reference

| Abstention State | When Triggered | Required Output |
|---|---|---|
| no_claim | UNRESOLVED mechanism, insufficient evidence | inspect_first guidance |
| blocked | evidence=insufficient, contradiction=material | explicit block + reason |
| internal_only | evidence supports internal but not external | internal output only |
| review_required | mixed evidence, confidence < threshold | flag for structured review |
| noise_rejected | KPI movement is within variance | no diagnostic output |

---

## Coverage Verification

| Decision | Owner File | Abstention Defined? | Abstention State Defined? |
|---|---|---|---|
| 1 | 03_Diagnostic_Router | yes | yes |
| 2 | 03_Lanes_KPI_AFX | yes | yes |
| 3 | 03_Diagnostic_Router | yes | yes |
| 4 | 02_Runtime_Stages (S04) | yes | yes |
| 5 | 02_Runtime_Stages (S05) | yes | yes |
| 6 | 04_Claim_Exposure_Gates | yes | yes |
| 7 | 03_Evidence_Uncertainty_Contradiction | yes | yes |
| 8 | 04_Entitlement_Recovery_Gates | yes | yes |
| 9 | 04_Entitlement_Recovery_Gates | yes | yes |
| 10 | 04_Entitlement_Recovery_Gates | N/A | yes |
| 11 | 04_Entitlement_Recovery_Gates | N/A | yes |
| 12 | 02_Runtime_Stages (S08A) | yes | yes |
| 13 | 04_Entitlement_Recovery_Gates | N/A | yes |
| 14 | 06_Public_Safe_Vocabulary | yes | yes |
| 15 | 04_Claim_Exposure_Gates | yes | yes |
| 16 | 03_Evidence_Uncertainty_Contradiction | yes | yes |
| 17 | 03_Data_Readiness_Outcome_Truth | yes | yes |
| 18 | 07_Validation_Gates | yes | yes |
| 19 | 04_Forbidden_Drift | N/A | yes |
| 20 | 00_BOOT | N/A | yes |
| 21 | 06_Admin_UI_Operations | yes | yes |
| 22 | 06_Admin_UI_Operations | yes | yes |
| 23 | 06_Admin_UI_Operations | yes | yes |
| 24 | 06_Admin_UI_Operations | yes | yes |
| 25 | 06_Admin_UI_Operations | yes | yes |
| 26 | 06_Admin_UI_Operations | yes | yes |
| 27 | 06_Admin_UI_Operations | yes | yes |
| 28 | 06_Admin_UI_Operations | yes | yes |
| 29 | 06_Admin_UI_Operations | yes | yes |
| 30 | 06_Admin_UI_Operations | yes | yes |
| 31 | 06_Admin_UI_Operations | yes | yes |
| 32 | 03_Lanes_KPI_AFX | yes | yes |
| 33 | 03_Lanes_KPI_AFX | yes | yes |
| 34 | 03_Lanes_KPI_AFX | yes | yes |
| 35 | 03_Lanes_KPI_AFX | yes | yes |
| 36 | 03_Lanes_KPI_AFX | yes | yes |
| 37 | 03_Lanes_KPI_AFX | yes | yes |
| 38 | 03_Lanes_KPI_AFX | yes | yes |
| 39 | 03_Derived_Diagnostic_Metrics | yes | yes |
| 40 | 03_Derived_Diagnostic_Metrics | yes | yes |
| 41 | 03_Derived_Diagnostic_Metrics | yes | yes |
| 42 | 03_Derived_Diagnostic_Metrics | yes | yes |
| 43 | 03_Derived_Diagnostic_Metrics | yes | yes |
| 44 | 03_Derived_Diagnostic_Metrics | yes | yes |
| 45 | 03_Derived_Diagnostic_Metrics | yes | yes |
| 46 | 03_Derived_Diagnostic_Metrics | yes | yes |
| 47 | 03_Derived_Diagnostic_Metrics | yes | yes |
| 48 | 03_Derived_Diagnostic_Metrics | yes | yes |
| 49 | 03_Derived_Diagnostic_Metrics | yes | yes |
| 50 | 03_Derived_Diagnostic_Metrics | yes | yes |
| 51 | 03_Derived_Diagnostic_Metrics | yes | yes |
| 52 | 03_Derived_Diagnostic_Metrics | yes | yes |
| 53 | 03_Derived_Diagnostic_Metrics | yes | yes |
| 54 | 03_Derived_Diagnostic_Metrics | yes | yes |
| 55 | 03_Derived_Diagnostic_Metrics | yes | yes |
| 56 | 03_Derived_Diagnostic_Metrics | yes | yes |
| 57 | 03_Derived_Diagnostic_Metrics | yes | yes |

---

## Related

- [[90_META/00_Source_Inventory]] — Source registry
- [[90_META/08_Unresolved_Items]] — Missing/unresolved tracker