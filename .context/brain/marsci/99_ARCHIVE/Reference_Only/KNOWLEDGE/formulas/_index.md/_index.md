---

uid: formulas-index
title: Formulas — Knowledge Surface
type: moc
status: canonical
tags: [moc, formulas, kpi, paid_media]
secrecy: INTERNAL
---

# 03 · Formulas

> KPI type system, formula registry, and semantic rules for paid_media.

## Sub-Layers (8)

| Sub-layer | KPIs | File |
|-----------|------|------|
| [[reach/|Reach]] | reach, unique_reach, frequency, frequency_distribution, sov, on_target_pct, cps_1000 | [[../03_Formulas/reach|source]] |
| [[delivery/|Delivery]] | cpm, vcpm, epcm, impressions, win_rate | [[../03_Formulas/delivery|source]] |
| [[engagement/|Engagement]] | ctr, cpc, vtr, cpv, engagement_rate | [[../03_Formulas/engagement|source]] |
| [[conversion/|Conversion]] | cvr, ctc, vtc, conversion_lag | [[../03_Formulas/conversion|source]] |
| [[economic/|Economic]] | roas, iroas, cac, ltv_cac, cm3, mer, payback_period, cpa, cpl, ltv | [[../03_Formulas/economic|source]] |
| [[auction/|Auction]] | impression_share, top_of_page_rate, quality_score, bid_density | [[../03_Formulas/auction|source]] |
| [[brand/|Brand]] | brand_lift, aided_awareness, consideration, purchase_intent | [[../03_Formulas/brand|source]] |
| retention | d1/d7/d30_retention, churn_rate, cohort_revenue | — |

## Formula Grammar Rules

From [[../authority/12_VOCAB_GRAMMAR_AND_SIGNATURE_FORMULA|12_VOCAB_GRAMMAR_AND_SIGNATURE_FORMULA]]:

- **Raw** — directly emitted by source system, no derivation
- **Direct** — deterministically computed from ≥2 raw metrics
- **Support** — volume-gated/confidence-gated; requires reconciliation against raw aggregates

## Key Principle

> **Registry Closure (Principle 12):** Every KPI reported in a ruling must resolve to one entry in this registry. A KPI absent from the registry does not exist in the system.

## Related

- [[01_Foundations/kpi-chain|KPI Chain]] — KPIs as terminal nodes computed by formulas
- [[01_Foundations/10-core-principles#3-raw-direct-support-reconciliation|Principle 3]] — Raw/Direct/Support classification
- [[../06_Lanes/_index|06 · Lanes]] — Which lane each formula operates in

## Source Files

Linked to: `brain/03_Formulas/`