---

uid: formula-registry
title: Formula Registry — KPI Formulas
type: reference
status: canonical
tags: [formulas, kpi, registry, reference]
source: MarSci_Engine_Consolidated_Master.md
source_section: Section 2, KPI Formula Registry
secrecy: INTERNAL
---

# Formula Registry — KPI Formulas

> Complete registry of KPI formulas with definitions, dependencies, and classification.

---

## Registry Closure Principle

> **Principle 12:** Every KPI reported in a ruling must resolve to one entry in this registry. A KPI absent from the registry does not exist in the system.

---

## KPI 5-Class System

| Class | Description | Formula Required |
|-------|-------------|------------------|
| `raw_truth_kpi` | Direct platform metric, no formula | No |
| `direct_derived_kpi` | Formula applied to raw KPIs | Yes |
| `support_gated_derived_kpi` | Derived only when support conditions met | Yes |
| `constraint_metric` | Contextualizes other KPIs | Sometimes |
| `measurement_overlay_metric` | Attribution overlay, not direct truth | Yes |

---

## Core Formula Registry

### Reach & Frequency

| KPI | Formula | Unit | Class | Dependencies |
|-----|---------|------|-------|--------------|
| CTR | `clicks / impressions` | % | direct_derived_kpi | clicks, impressions |
| CPC | `cost / clicks` | $ | direct_derived_kpi | cost, clicks |
| CPM | `(cost / impressions) * 1000` | $ | direct_derived_kpi | cost, impressions |
| CVR | `conversions / clicks` | % | direct_derived_kpi | conversions, clicks |
| CPA | `cost / conversions` | $ | direct_derived_kpi | cost, conversions |
| ROAS | `revenue / cost` | ratio | direct_derived_kpi | revenue, cost |
| Frequency | `impressions / reach` | ratio | direct_derived_kpi | impressions, reach |

### Extended KPI Registry

| KPI | Formula | Unit | Class | Dependencies |
|-----|---------|------|-------|--------------|
| VTR | `video_views / impressions` | % | direct_derived_kpi | video_views, impressions |
| CPV | `cost / video_views` | $ | direct_derived_kpi | cost, video_views |
| CTC | `click-through conversions / clicks` | % | direct_derived_kpi | click-through conversions, clicks |
| VTC | `view-through conversions / views` | % | direct_derived_kpi | view-through conversions, views |
| iROAS | `(revenue - cost) / cost` | ratio | direct_derived_kpi | revenue, cost |
| CAC | `total_cost / new_customers` | $ | direct_derived_kpi | total_cost, new_customers |
| LTV | `revenue_per_customer / (1 - retention_rate)` | $ | derived | various |
| LTV:CAC | `LTV / CAC` | ratio | derived | LTV, CAC |
| MER | `revenue / total_spend` | ratio | direct_derived_kpi | revenue, total_spend |
| Payback | `customer_value / CAC` | % | derived | customer_value, CAC |

---

## KPI Roles in Signature

| Role | Definition | Examples |
|------|-----------|----------|
| `cause` | Upstream KPI initiating the pattern | CPA, REACH, ATC |
| `mechanism` | Intermediate KPI transmitting effect | CPM, CPC, CTR, FREQUENCY |
| `effect` | Observable downstream symptom | CVR, ROAS, REVENUE |

---

## Signal Direction Taxonomy

| Direction | Token | Meaning |
|-----------|-------|---------|
| UP | `_UP` | Increases vs baseline |
| DOWN | `_DOWN` | Decreases vs baseline |
| FLAT | `_FLAT` | Stable within tolerance |
| SPIKE | `_SPIKE` | Sharp spike then revert |
| WORSENING | `_WORSENING` | Direction is bad (context-dependent) |

---

## KPI Chain Arrow Format (Display)

```
PA-001::PRIMARY: CTR:UP, CVR:DOWN, REELS_SHARE:UP, CPA:WORSENING
→ Display: CTR↑ → CVR↓ → REELS_SHARE↑ → CPA↑ (cause→mechanism→effect)
```

---

## Formula Grammar Rules

1. **Raw** — directly emitted by source system, no derivation
2. **Direct** — deterministically computed from >= 2 raw metrics
3. **Support** — volume-gated/confidence-gated; requires reconciliation against raw aggregates
4. **Derived** — computed from other derived metrics (requires full dependency chain)

---

## Source

- Section 2 — KPI Formula Registry (Consolidated Master)
- Section 3 — KPI Classification System