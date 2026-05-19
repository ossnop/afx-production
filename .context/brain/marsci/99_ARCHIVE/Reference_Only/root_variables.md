# ---
# id: archive_root_variables
# title: Root Variables
# type: reference
# status: archive_only
# domain: archive
# portable: true
# external_refs_allowed: false
# source_origin: archived
# source_file: local_only
# aliases: []
# related: []
# ---

---
title: Root Variables — The Minimal Emission per Lane
type: atomic
status: canonical
tags: [atomic, foundations, lanes, root-variables]
---

# Root Variables

> Each lane must emit a **minimal set of lane-pure variables**. These are the raw inputs from which all downstream KPIs are derived. Below the minimal set, a lane is "partial" and cannot be trusted for diagnosis.

## Why Root Variables Matter

The spine propagates only what each lane **emits**. If a lane's emission is incomplete or lane-impure, every downstream ruling is compromised. Root variables are the smallest set that preserves the chain's diagnosability.

## Minimal Root Variables by Lane

### Creative

- `creative_id` (stable identity)
- `creative_variant_count` (diversity input)
- `creative_diversity_index` (direct, computed)
- `hook_window_duration` (for video)
- `creative_first_serve_timestamp`

### Signal

- `signal_source` (query | context | event | cohort)
- `intent_class` (categorical, source-specific)
- `intent_confidence` (support, calibration required)
- `signal_volume`
- `signal_freshness_latency`

### Audience

- `audience_id`
- `audience_size` (reached)
- `audience_frequency_distribution`
- `audience_composition_vector` (segment shares)
- `audience_saturation_index` (direct)

### Placement

- `placement_id`
- `placement_type` (inventory class)
- `placement_mix_share`
- `impressions`
- `viewable_impressions`

### Auction

- `bids_submitted`
- `bids_won`
- `win_rate` (direct)
- `cpm_paid`
- `auction_pressure_index` (support)

### Funnel

- `clicks`
- `landings`
- `micro_conversions`
- `macro_conversions`
- `abandon_events`

### Measurement

- `attribution_model_id`
- `attribution_touch_sequence`
- `deduplicated_conversion_count`
- `observed_delay_distribution`
- `calibration_residual`

## Lane Purity Check

For each variable, ask:

1. Does it measure the causal slot of exactly one lane? (If no → lane-impure → reject)
2. Can it be derived purely from downstream lanes? (If yes → it belongs downstream → reject at this lane)
3. Is its unit and aggregation rule declared? (If no → add before admission)

Any variable that fails the check is quarantined and enters the [[../_meta/drift-register|Drift Register]].

## Handoff Variables (edge emissions)

At each edge `L₁ → L₂`, the following must be present:

| Edge | Handoff payload |
|---|---|
| Creative → Signal | creative_id × impressions × signal_capture |
| Signal → Audience | intent_class × volume × audience_binding |
| Audience → Placement | audience_id × reach × placement_eligibility |
| Placement → Auction | placement_id × impressions × bid_request_count |
| Auction → Funnel | win_rate × cpm × clicks |
| Funnel → KPI | macro_conversions × revenue × attribution_touch |

A missing handoff variable ⇒ the ruling cannot cross the boundary.

## What is NOT a Root Variable

- Aggregated KPIs (those are derived, not root).
- Dashboard composites (those are alias-layer).
- Vendor "quality scores" without calibration (those are support candidates, not root).

## Related

- [[causal-chain-reasoning]]
- [[causal-system-model]]
- [[kpi-chain]]
- [[../06_Lanes/_index|06 · Lanes]]

## Related

- [[99_ARCHIVE/00_Archive_Index]]