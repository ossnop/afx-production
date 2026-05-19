---
id: derived-diagnostic-metrics
title: "04 Derived Diagnostic Metrics"
type: domain
status: active_supporting
secrecy: INTERNAL
portable: true
external_refs_allowed: false
canonical_owner: false
source_ids:
  - USER-DIR-001
related:
  - 03_DOMAIN/01_Lanes_KPI_AFX
  - 03_DOMAIN/02_Evidence_Uncertainty_Contradiction
  - 03_DOMAIN/03_Data_Readiness_Outcome_Truth
---

# 04 Derived Diagnostic Metrics

> Status: **active_supporting**
> Secrecy: INTERNAL
> Classification: internal_derived_diagnostic_metrics
> Exposure: admin=allowed, internal=allowed, member=bounded_if_defined, public=forbidden

---

## Global Rules

1. **Core KPI remains observable outcome signal.** Derived metric is diagnostic support only.
2. **KPI movement is not root cause by itself.**
3. **Derived metric must declare input, formula, window, owner, and claim boundary.**
4. **If input definition is missing, metric state must be `blocked` or `evidence_insufficient`.**
5. **If derived metric contradicts revenue/profit/incrementality evidence, claim must downgrade.**

**Not:** canonical_finance_metric, ROAS_replacement, incrementality_proof, market_share_proof, revenue_quality_proof.

---

## Metric Group 1 — Node Economics

### yield_efficiency_index

```
formula: sum(yield) / (sum(cost) / 1000)
meaning: Yield units generated per 1,000 currency spend.
owner: analytics_service
use_for:
  - cluster_productivity
  - high_yield_segment_detection
  - locale_or_keyword_cluster_ranking
blocked_if:
  - node_undefined
  - yield_undefined
  - cost_missing
  - window_missing
```

### marginal_cost_per_node

```
formula: delta(cost) / delta(yield)
meaning: Incremental cost required to generate one additional yield/node unit.
owner: analytics_service
use_for:
  - scale_decision
  - saturation_detection
  - budget_increment_check
blocked_if:
  - delta_yield_zero
  - insufficient_history
  - unstable_window
recommended_window: 3d, 7d
```

### burn_concentration_index

```
formula: sum(cost_top_15_percent_nodes) / sum(total_cost)
meaning: Share of spend consumed by top 15% highest-spend nodes.
owner: analytics_service
use_for:
  - spend_concentration_detection
  - burner_node_isolation
  - budget_rebalance
interpretation:
  high_value_possible: Winner concentration if yield/revenue quality is also high.
  high_risk_possible: Burn concentration if yield/revenue quality is weak.
```

---

## Metric Group 2 — Incrementality / Causal Lift

### incremental_conversions_per_spend (ICPD)

```
formula: incremental_conversions / spend
aliases:
  - ICPD
  - incremental_conversions_per_dollar
meaning: Incremental conversions generated per spend unit.
owner: analytics_service
use_for:
  - causal_efficiency
  - campaign_holdout_decision
  - budget_reallocation
required:
  - experiment_or_valid_counterfactual
  - treatment_group
  - control_or_baseline
  - confidence_interval
blocked_if:
  - no_incrementality_design
  - attribution_only_data
  - insufficient_sample
```

### incremental_roas

```
formula: incremental_revenue / spend
meaning: Revenue caused by media spend, not merely observed after spend.
owner: analytics_service
use_for:
  - causal_budget_decision
  - channel_true_value_check
claim_boundary:
  - requires_incrementality_evidence
  - cannot_be_inferred_from_platform_roas_alone
```

### lift_confidence_band

```
formula: confidence_interval_width / absolute_lift_estimate
meaning: How stable the lift estimate is relative to the lift.
owner: analytics_service
use_for:
  - decide_full_claim_vs_bounded_claim
  - test_readiness
blocked_if:
  - confidence_interval_missing
  - absolute_lift_approx_zero
```

---

## Metric Group 3 — Marginal / Saturation

### marginal_roas

```
formula: delta(revenue_or_value) / delta(spend)
meaning: Return from the next spend increment.
owner: analytics_service
use_for:
  - scale_or_hold_decision
  - saturation_detection
blocked_if:
  - no_spend_variation
  - unstable_measurement
  - revenue_missing
```

### marginal_cac

```
formula: delta(spend) / delta(new_customers)
meaning: Incremental acquisition cost for next customer cohort.
owner: analytics_service
use_for:
  - budget_ceiling_detection
  - acquisition_efficiency
blocked_if:
  - delta_customers_zero
  - customer_definition_missing
```

### saturation_pressure_index

```
formula: marginal_roas / average_roas
meaning: Whether marginal return is weakening versus average return.
owner: analytics_service
use_for:
  - scale_stability_check
  - saturation_warning
interpretation:
  below_1: "marginal efficiency weaker than historical average"
  near_1: "scale may still be stable"
  above_1: "marginal efficiency currently stronger than average"
```

---

## Metric Group 4 — Visibility / Demand Capture

### visibility_gap

```
formula: 1 - search_impression_share
meaning: Remaining eligible visibility not captured.
owner: analytics_service
use_for:
  - search_scale_headroom
  - under_served_locale_detection
blocked_if:
  - search_impression_share_missing
```

### opportunity_density

```
formula: (1 - search_impression_share) / active_node_count
meaning: Visibility gap per active node.
owner: analytics_service
use_for:
  - cluster_expansion_priority
blocked_if:
  - active_node_count_zero
  - node_undefined
```

### demand_capture_gap

```
formula: eligible_demand - captured_demand
meaning: Demand available but not captured.
owner: analytics_service
use_for:
  - budget_vs_rank_vs_coverage_diagnosis
required:
  - eligible_demand_proxy
  - captured_demand_measure
```

### query_coverage_ratio

```
formula: active_query_clusters / eligible_query_clusters
meaning: How much of the available query universe is covered.
owner: analytics_service
use_for:
  - keyword_expansion
  - locale_expansion
  - search_structure_audit
blocked_if:
  - eligible_query_clusters_undefined
```

---

## Metric Group 5 — Media Quality / Attention

### viewable_reach_ratio

```
formula: viewable_impressions / served_impressions
meaning: Share of served impressions likely viewable.
owner: analytics_service
use_for:
  - media_quality_check
  - inventory_quality_gate
blocked_if:
  - viewability_signal_missing
```

### attention_adjusted_cpm

```
formula: cost / (qualified_attention_units / 1000)
meaning: Cost per thousand qualified attention units.
owner: analytics_service
use_for:
  - media_quality_comparison
  - creative_surface_optimization
required:
  - attention_proxy_or_vendor_signal
  - viewability_signal
claim_boundary:
  - internal_only_unless_source_disclosed
```

### invalid_traffic_risk_index

```
formula: invalid_or_suspicious_impressions / served_impressions
meaning: Risk that media delivery quality is polluted.
owner: analytics_service
use_for:
  - inventory_audit
  - campaign_quality_downgrade
blocked_if:
  - no_quality_signal
```

### attention_quality_score

```
formula: weighted(viewability, dwell, interaction, scroll_depth, valid_device_signal)
meaning: Internal quality-weighted media exposure score.
owner: analytics_service
use_for:
  - traffic_quality_classification
  - creative_surface_comparison
forbidden_claim:
  - "proves conversion lift"
```

---

## Metric Group 6 — Journey / Form / CRM Friction

### form_start_to_submit_loss

```
formula: 1 - form_submit / form_start
meaning: Share of started forms that do not submit.
owner: analytics_service
use_for:
  - funnel_friction_detection
  - landing_page_repair
blocked_if:
  - form_start_missing
  - form_submit_missing
```

### field_abandonment_index

```
formula: abandonments_at_field / form_starts
meaning: Which form field causes dropoff.
owner: analytics_service
use_for:
  - field_level_friction_detection
  - form_optimization_priority
privacy_guardrails:
  - no_password_capture
  - no_payment_card_capture
  - no_secret_field_capture
  - projected_or_hashed_value_only
```

### journey_revenue_density

```
formula: revenue / journey_count
meaning: Revenue generated per journey path.
owner: analytics_service
use_for:
  - route_quality_ranking
  - source_path_prioritization
blocked_if:
  - revenue_missing
  - journey_count_missing
```

### source_to_revenue_lag

```
formula: time(revenue_event) - time(first_source_event)
meaning: Delay between acquisition source and monetization.
owner: analytics_service
use_for:
  - attribution_window_design
  - CRM_nurture_timing
```

---

## Metric Group 7 — Profit / Unit Economics

### contribution_roas

```
formula: contribution_margin / ad_spend
meaning: ROAS adjusted for margin, not gross revenue.
owner: analytics_service
use_for:
  - finance_safe_scaling
  - pricing_sensitive_campaigns
required:
  - margin_data
blocked_if:
  - margin_data_missing
```

### payback_period

```
formula: days_until_cumulative_margin_exceeds_acquisition_cost
meaning: How long acquisition takes to pay back.
owner: analytics_service
use_for:
  - subscription_package_scaling
  - cashflow_risk
required:
  - margin_tracking
  - customer_acquisition_cost
```

### ltv_to_cac_ratio

```
formula: customer_lifetime_value / customer_acquisition_cost
meaning: Unit economics health.
owner: analytics_service
use_for:
  - acquisition_efficiency
  - scaling_decision
claim_boundary:
  - requires_ltv_model
  - cannot_use_short_window_revenue_as_ltv_without_note
```

---

## Claim Rules

**Allowed claims:**
- "This metric suggests a scale candidate."
- "This metric suggests burn concentration."
- "This metric indicates visibility headroom."
- "This metric indicates possible funnel friction."
- "This metric supports a bounded diagnostic hypothesis."

**Forbidden claims:**
- "This proves ROAS improvement."
- "This proves incrementality."
- "This proves market share."
- "This guarantees scale."
- "This replaces experiment evidence."
- "This is universally accepted as a standard KPI."

---

## Decision Use

| Decision | Required Signals |
|---|---|
| `scale_candidate` | high_yield_efficiency OR incremental_efficiency AND stable_or_improving_marginal_cost AND non_blocking_visibility_or_demand_gap AND no_negative_profit_or_quality_signal |
| `burn_candidate` | high_burn_concentration AND weak_yield_or_revenue_quality AND rising_marginal_cost AND quality_or_friction_contradiction |
| `repair_candidate` | journey_friction_high AND field_or_step_dropoff_identified AND source_quality_not_primary_blocker |
| `hold_candidate` | insufficient_history OR missing_metric_definition OR contradictory_profit_or_incrementality_signal |

---

## Related

- [[03_DOMAIN/01_Lanes_KPI_AFX]] — Lane definitions and node economics
- [[03_DOMAIN/02_Evidence_Uncertainty_Contradiction]] — Evidence and claim rules
- [[03_DOMAIN/03_Data_Readiness_Outcome_Truth]] — Data readiness constraints