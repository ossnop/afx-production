---

id: lanes-kpi-afx
title: "01 Lanes KPI AFX"
type: domain
status: active_core
secrecy: INTERNAL
portable: true
external_refs_allowed: false
canonical_owner: false
source_ids:
  - USER-DIR-001
  - USER-DIR-001
  - AFX-LANE-MODEL
  - AFX-AFX-SPEC
related:
  - 03_DOMAIN/02_Evidence_Uncertainty_Contradiction
  - 03_DOMAIN/03_Data_Readiness_Outcome_Truth
---

# 01 Lanes, KPI, and AFX

> Status: **active_canonical**
> Secrecy: INTERNAL
> Max lines: ~200

---

## Diagnostic Lanes

Lanes are the **primary causal categories** the system maps KPI signals to.

| Lane | Code | KPI Indicators | Normalization Group |
|---|---|---|---|
| Creative | CREATIVE | CTR, CPC, Frequency | frequency_normalized |
| Signal | SIGNAL | Signal density, event gaps | volume_normalized |
| Audience | AUDIENCE | CTR, CVR by segment | reach_normalized |
| Placement | PLACEMENT | CTR, CVR by placement | placement_normalized |
| Auction | AUCTION | CPC, CPM, CPA | cost_normalized |
| Funnel | FUNNEL | CVR, ATC, IC by stage | stage_normalized |
| Measurement | MEASUREMENT | Attribution coherence, event integrity | measurement_bounded |

---

## KPI Rule — Critical

> **KPI is downstream observation — never root cause.**

KPI movement is a **symptom** that triggers diagnosis. It does not explain itself.

```
KPI observed → lane identified → mechanism hypothesized → evidence evaluated → claim bounded
```

**Forbidden:** Diagnosing "CTR is down" without mapping to a lane and mechanism.

---

## AFX — Anchor + Flow + Exception

AFX is the **diagnostic pattern taxonomy**:

```
AFX = Anchor + Flow + Exception
```

| Component | Definition | Example |
|---|---|---|
| **Anchor** | The primary KPI context | Creative Relevance, Audience Intent, Auction Pressure |
| **Flow** | Direction and behavior pattern | fatigue, dilution, drift, spike, trap |
| **Exception** | The anomaly type | mismatch, leak, collapse, erosion |

---

## Anchor Codes

| Anchor | Code | Primary Lane |
|---|---|---|
| Creative Relevance | ANCHOR_CR | CREATIVE |
| Audience Intent | ANCHOR_AI | AUDIENCE |
| Placement Mix | ANCHOR_PM | PLACEMENT |
| Auction Pressure | ANCHOR_AP | AUCTION |
| Funnel Friction | ANCHOR_FF | FUNNEL |
| Signal Density | ANCHOR_SD | SIGNAL |
| Event Integrity | ANCHOR_EI | MEASUREMENT |

---

## Flow Codes

| Flow | Behavior | Typical Evidence |
|---|---|---|
| fatigue | Repeated exposure reducing response | CTR↓, Frequency↑ |
| trap | Top-funnel curiosity widening but weakening downstream quality | CTR↑, CVR↓ |
| dilution | Broadening weakening quality density | CTR↓, Reach↑ |
| drift | Gradual shift from baseline | Cumulative deviation |
| spike | Sudden short-lived movement | Single-window anomaly |
| leak | Progressive stage-by-stage weakening | CVR↓ by stage |
| collapse | Sudden total breakdown | All metrics affected |
| erosion | Slow continuous degradation | Multi-window trend |

---

## Exception Codes

| Exception | Meaning | Lane |
|---|---|---|
| mismatch | Anchor-behavior mismatch | CREATIVE |
| inversion | Expected direction reversed | PLACEMENT |
| break | Integrity failure | MEASUREMENT |
| decay | Signal degradation over time | SIGNAL |

---

## Lane Resolution Rule (S03)

```
1. Map KPI movement to primary lane using indicator table
2. Compute lane_confidence (0.0–1.0)
3. If confidence < 0.6 → emit review_required + alternative lanes
4. Output: primary_lane, lane_confidence, lane_candidates[]
5. FORBID: surface/group routing — use explicit lane name only
```

---

## Node Economics Derived Diagnostic Metrics

> Classification: **experimental_internal**
> Exposure: admin=allowed, internal=allowed, member=bounded_if_defined, public=forbidden
> Not: canonical_finance_metric, ROAS_replacement, incrementality_proof, revenue_quality_proof

### Required Definitions Before Use

| Term | Required | Examples | Rule |
|---|---|---|---|
| `node` | yes | locale, keyword_cluster, route_cluster, lead_unit, market_cell | Node must be defined before metric can be computed. |
| `yield` | yes | qualified_leads, valid_nodes_created, conversion_units, market_coverage_units | Yield must be business-valid, not arbitrary count. |
| `cost` | yes | Google Ads spend, campaign spend, blended_acquisition_cost | Cost source must be declared. |
| `window` | yes | daily, 3d, 7d, 30d, campaign_lifetime | Window must be stable and declared. |

### Metrics

#### yield_efficiency_index

```
formula: sum(yield) / (sum(cost) / 1000)
meaning: Yield units generated per 1,000 currency spend.
use_for:
  - compare_cluster_productivity
  - detect_high_yield_segments
  - rank_locale_or_keyword_clusters
blocked_if:
  - node_undefined
  - yield_undefined
  - cost_missing
```

#### marginal_cost_per_node

```
formula: delta(cost) / delta(yield)
meaning: Incremental cost required to create one additional yield/node unit.
use_for:
  - scale_decision
  - saturation_detection
  - budget_increment_check
blocked_if:
  - delta_yield_zero
  - unstable_window
  - insufficient_history
recommended_window: 3d, 7d
```

#### visibility_gap

```
formula: 1 - search_impression_share
meaning: Remaining eligible search visibility not captured.
use_for:
  - market_ceiling_check
  - under_served_locale_detection
  - scale_potential
note: Preferred over raw Search_IS / Node_Count as canonical visibility opportunity metric.
blocked_if:
  - search_impression_share_missing
```

#### opportunity_density

```
formula: (1 - search_impression_share) / active_node_count
meaning: Visibility gap per active node.
use_for:
  - identify_under_served_clusters
  - prioritize_expansion
blocked_if:
  - active_node_count_zero
  - search_impression_share_missing
```

#### burn_concentration_index

```
formula: sum(cost_top_15_percent_nodes) / sum(total_cost)
meaning: Share of spend consumed by top 15% highest-spend nodes.
use_for:
  - detect_spend_concentration
  - isolate_burner_nodes
  - rebalance_budget
  - prioritize_audit
interpretation:
  high_value_possible: Winner concentration if yield/revenue quality is also high.
  high_risk_possible: Burn concentration if yield/revenue quality is weak.
```

### Claim Rules

**Allowed claims:**
- "This cluster is more cost-efficient per defined node."
- "Marginal cost per node is rising."
- "Spend is concentrated in a small share of nodes."
- "Visibility gap suggests possible scale headroom."

**Forbidden claims:**
- "This proves higher ROAS."
- "This proves incrementality."
- "This is better than ROAS."
- "This guarantees scale."
- "This proves market share."

### Decision Use

| Decision | Required Signals |
|---|---|
| `scale_candidate` | high_yield_efficiency AND stable_or_declining_marginal_cost AND non_blocking_visibility_gap AND no_negative_revenue_quality_signal |
| `burn_candidate` | high_burn_concentration AND weak_yield_efficiency AND rising_marginal_cost AND weak_conversion_or_revenue_quality |
| `hold_candidate` | insufficient_history OR unstable_node_definition OR missing_yield_definition OR contradiction_between_yield_and_revenue |

---

## Related

- [[03_DOMAIN/02_Evidence_Uncertainty_Contradiction]] — Evidence, uncertainty, confidence
- [[03_DOMAIN/03_Data_Readiness_Outcome_Truth]] — Data readiness and outcome truth model
- [[03_DOMAIN/04_Derived_Diagnostic_Metrics]] — Full derived diagnostic metrics reference