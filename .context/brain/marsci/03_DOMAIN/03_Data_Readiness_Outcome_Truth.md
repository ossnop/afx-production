---

id: data-readiness-outcome-truth
title: "03 Data Readiness Outcome Truth"
type: domain
status: active_supporting
secrecy: INTERNAL
portable: true
external_refs_allowed: false
canonical_owner: false
source_ids:
  - USER-DIR-001
  - USER-DIR-001
  - AFX-VAULT-SCHEMA
  - AFX-VALIDATION-POSITIONING
related:
  - 03_DOMAIN/01_Lanes_KPI_AFX
  - 03_DOMAIN/02_Evidence_Uncertainty_Contradiction
---

# 03 Data Readiness and Outcome Truth

> Status: **active_canonical**
> Secrecy: INTERNAL
> Max lines: ~200

---

## Data Readiness Gates

Every diagnostic requires data readiness checks before proceeding.

### Gate 1: Data Freshness

| Freshness | Condition | Outcome |
|---|---|---|
| **current** | < 24h old | Proceed |
| **stale** | 24–72h old | Emit warning; proceed with boundary note |
| **expired** | > 72h old | Block claim; require fresh data |

### Gate 2: Measurement Validity

| Validity | Condition | Outcome |
|---|---|---|
| **valid** | Attribution path coherent, event integrity confirmed | Proceed |
| **partial** | Minor attribution gaps | Emit bounded claim with measurement caveat |
| **invalid** | Attribution broken or event integrity failed | Block external claim; internal_only |

### Gate 3: Completeness

| Completeness | Condition | Outcome |
|---|---|---|
| **complete** | All required fields present | Proceed |
| **partial** | Some optional fields missing | Proceed with warning |
| **incomplete** | Required fields missing | Block or emit no_claim |

---

## Outcome Truth Model

The outcome truth model governs what the system can claim about diagnostic outcomes.

### Truth Hierarchy

| Level | Truth Type | Claimable |
|---|---|---|
| 1 | Observed KPI movement | Yes — fact |
| 2 | Lane mapping | Yes — with confidence |
| 3 | Mechanism hypothesis | Yes — with boundary |
| 4 | Recovery recommendation | Yes — with entitlement and evidence gates |
| 5 | Causal attribution | No — system does not claim causal attribution |
| 6 | Incremental lift | No — requires controlled experiment |
| 7 | Exact ROI | No — measurement maturity rarely supports |

### Claimable vs Non-Claimable

| Claimable | Not Claimable Without Test |
|---|---|
| "CTR declined 15% in window" | "Creative fatigue caused the decline" |
| "Audience quality weakened" | "Exact lift from audience refinement" |
| "Recovery is recommended" | "Guaranteed 20% improvement" |
| "Bounded structural fix recommended" | "Exact ROI contribution" |

---

## Measurement Maturity Levels

| Level | Code | Claim Ceiling |
|---|---|---|
| Traffic only | `traffic_only` | bounded |
| Engagement partial | `engagement_partial` | bounded |
| Engagement valid | `engagement_valid` | bounded_or_full |
| Purchase partial | `purchase_partial` | bounded |
| Purchase valid | `purchase_valid` | full_when_supported |
| Customer valid | `customer_valid` | full_when_supported |
| Measurement bounded | `measurement_bounded` | bounded |
| Not applicable | `not_applicable` | no_claim or blocked |

---

## Validation Authority (L5)

L5 validation belongs **downstream** of diagnosis:
- L5 validates outcomes, not hypotheses
- L5 **cannot** rewrite observation records
- L5 **cannot** treat post-hoc narrative as proof
- L5 **cannot** mutate layer contracts

**Closure Rule:** A case is not closed until L5 assigns explicit validation status. Silence is not a valid state.

---

## Node Economics Derived Metrics — Data Readiness Constraints

Node economics derived metrics (**yield_efficiency_index**, **marginal_cost_per_node**, **visibility_gap**, **opportunity_density**, **burn_concentration_index**) are subject to the same data readiness rules as all other diagnostic outputs.

**Required definitions must be satisfied before computation:**

| Requirement | Applies To | Consequence If Missing |
|---|---|---|
| `node` defined | all node_economics metrics | `evidence_insufficient` — metric blocked |
| `yield` declared and business-valid | all node_economics metrics | `evidence_insufficient` — metric blocked |
| `cost` source declared | all node_economics metrics | `evidence_insufficient` — metric blocked |
| `window` stable and declared | marginal_cost_per_node | `evidence_insufficient` — metric blocked |
| `search_impression_share` available | visibility_gap, opportunity_density | `evidence_insufficient` — metric blocked |
| `active_node_count > 0` | opportunity_density | `evidence_insufficient` — metric blocked |

**Measurement maturity applies:**
- If underlying KPI data is `measurement_bounded`, node economics metrics are also `bounded`.
- Node economics metrics **cannot** upgrade a `bounded` measurement maturity to `full`.

**Forbidden inference chain:**
```
node_economics_metric → ROAS_replacement
node_economics_metric → incrementality_proof
node_economics_metric → revenue_quality_proof
node_economics_metric → market_share_proof
```

---

## Related

- [[03_DOMAIN/01_Lanes_KPI_AFX]] — Lane definitions and node economics metrics
- [[03_DOMAIN/02_Evidence_Uncertainty_Contradiction]] — Evidence and claim rules